import json
import base64
import os
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.core.files.base import ContentFile
from django.utils.text import slugify
from django.utils import timezone

from products.models import Product, Category
from customers.models import Customer
from orders.models import Order, OrderItem
from reviews.models import Review
from coupons.models import Coupon
from dashboard.models import StoreSetting

def index_view(request):
    products = Product.objects.all().select_related('category')
    reviews = Review.objects.all().order_by('-created_at')[:6]
    store_settings = StoreSetting.get_settings()
    
    # Identify which default/mock products have been deleted from database,
    # so we can explicitly seed them as deleted in localStorage.
    hardcoded_product_names = [
        "Sunsilk Shampoo", "Tresemme Shampoo", "Coconut Hair Oil",
        "CeraVe Sunblock", "Rivaj Sunblock", "Beauty of Joseon Skincare",
        "Aloe Vera Herbal Gel", "Face Serum Set", "Skincare Essentials Set",
        "Cleansing Face Mask", "Mud Face Mask", "Peel-Off Face Mask",
        "Lip Sleeping Mask", "Vaseline Lip Therapy",
        "Miss Rose Beige 1 Foundation", "Miss Rose Natural Foundation",
        "Natural Foundation", "Beige 1 Foundation", "Kashees Foundation",
        "Kashees Natural Foundation", "MARS Foundation", "Miss Rose Matte Ivory Foundation",
        "BB Cream", "Beige 1 BB Cream", "Beige 2 BB Cream", "Natural BB Cream",
        "Liquid Concealer", "Cossy Primer", "Makeup Fixer", "MAC Red Lipstick",
        "MAC Red Matte Lipstick", "MAC Maroon Lipstick", "Rosy Pink Lipstick",
        "Rosy Red Lipstick", "Miss Rose Nude Pink Lipstick", "Miss Rose Skin Tone Lipstick",
        "Miss Rose Brown Matte Lipstick", "Huda Brown Lipstick", "Huda Brown Shade Lipstick",
        "Huda Pink Fly Lipstick", "Huda Skin Shade Lipstick", "MAC Pink Lip Gloss",
        "MAC Glossy Brown Lip Gloss", "Huda Red Berry Lip Gloss", "Huda Velvet Brown Lip Gloss",
        "ELF Waterproof Liner", "NYX Epic Ink Liner", "L'Oreal Liner", "MAC Eyeliner",
        "Matte Eyeliner", "High Volume Mascara", "MAC Lash Waterproof Mascara",
        "MARS Mascara", "NARS Mascara", "Dior Perfume", "J. Perfumes",
        "Janan Intense Perfume", "Janan J. Perfume", "Zara Perfume"
    ]
    
    existing_names = set(Product.objects.values_list('name', flat=True))
    deleted_products = [name for name in hardcoded_product_names if name not in existing_names]

    context = {
        'products': products,
        'reviews': reviews,
        'store_settings': store_settings,
        'deleted_products': deleted_products,
    }
    return render(request, 'index.html', context)

@staff_member_required(login_url='/admin/login/')
def admin_dashboard_view(request):
    products = Product.objects.all().select_related('category')
    orders = Order.objects.all().prefetch_related('items').order_by('-created_at')
    reviews = Review.objects.all().order_by('-created_at')
    coupons = Coupon.objects.all()
    store_settings = StoreSetting.get_settings()
    
    # Sync low stock alerts and totals
    low_stock = products.filter(stock__lte=12).count()
    total_revenue = sum(order.total_price for order in orders)
    active_sales = products.filter(sale_price__isnull=False).count()
    
    context = {
        'products': products,
        'orders': orders,
        'reviews': reviews,
        'coupons': coupons,
        'store_settings': store_settings,
        'low_stock_count': low_stock,
        'total_revenue': total_revenue,
        'active_sales_count': active_sales,
    }
    return render(request, 'admin.html', context)

@csrf_exempt
def login_register_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            name = data.get('name', '').strip()
            email = data.get('email', '').strip()
            password = data.get('password', '').strip()
            
            if not email or not password:
                return JsonResponse({'success': False, 'message': 'Email and Password are required.'}, status=400)
            
            # Check if user exists
            try:
                user = User.objects.get(email=email)
                # Try to authenticate
                user = authenticate(username=user.username, password=password)
                if user is not None:
                    login(request, user)
                    customer = Customer.objects.filter(user=user).first()
                    return JsonResponse({
                        'success': True,
                        'message': 'Logged in successfully.',
                        'user': {'name': customer.full_name if customer else user.first_name, 'email': user.email}
                    })
                else:
                    return JsonResponse({'success': False, 'message': 'Incorrect credentials.'}, status=401)
            except User.DoesNotExist:
                # Register a new customer
                username = email.split('@')[0]
                # Keep username unique
                counter = 1
                orig_username = username
                while User.objects.filter(username=username).exists():
                    username = f"{orig_username}{counter}"
                    counter += 1
                
                first_name = name or username
                user = User.objects.create_user(username=username, email=email, password=password, first_name=first_name)
                customer = Customer.objects.create(user=user, full_name=first_name, email=email)
                login(request, user)
                return JsonResponse({
                    'success': True,
                    'message': 'Account registered and logged in.',
                    'user': {'name': customer.full_name, 'email': user.email}
                })
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=500)
    return JsonResponse({'success': False, 'message': 'POST request required.'}, status=405)

@csrf_exempt
def logout_api(request):
    logout(request)
    return JsonResponse({'success': True, 'message': 'Logged out.'})

@csrf_exempt
def sync_orders_api(request):
    if request.method == 'POST':
        try:
            orders_data = json.loads(request.body)
            # Ensure it is a list of orders (since JS sends array of orders)
            if not isinstance(orders_data, list):
                orders_data = [orders_data]
                
            for order_item in orders_data:
                order_id_str = order_item.get('id', '')
                # Strip out #DE- prefix to store integer if needed, or keep it in field
                customer_name = order_item.get('customer', 'Website Customer')
                phone = order_item.get('phone', '')
                address = order_item.get('address', '')
                payment = order_item.get('payment', 'COD')
                status = order_item.get('status', 'Pending')
                total = order_item.get('total', 0)
                items = order_item.get('items', [])
                
                # Check if order already exists in db to prevent duplicates
                clean_id = order_id_str.replace('#DE-', '').strip()
                try:
                    db_id = int(clean_id) if clean_id.isdigit() else None
                except ValueError:
                    db_id = None
                
                if db_id and Order.objects.filter(id=db_id).exists():
                    # Update status if needed, but skip creation
                    continue
                
                # Retrieve or create customer profile
                customer = None
                if request.user.is_authenticated:
                    customer = Customer.objects.filter(user=request.user).first()
                if not customer and phone:
                    customer = Customer.objects.filter(phone=phone).first()
                if not customer:
                    customer = Customer.objects.create(full_name=customer_name, phone=phone, address=address, email=f"guest_{db_id or 'order'}@divaessence.com")
                
                # Create Order
                order = Order(
                    customer=customer,
                    customer_name=customer_name,
                    phone=phone,
                    address=address,
                    payment_method=payment,
                    status=status,
                    total_price=total
                )
                if db_id:
                    order.id = db_id
                order.save()
                
                # Create Order Items
                for item in items:
                    prod_name = item.get('name', '')
                    qty = item.get('quantity', 1)
                    price = item.get('price', 0)
                    product = Product.objects.filter(name__iexact=prod_name).first()
                    
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        product_name=prod_name,
                        quantity=qty,
                        price=price
                    )
            return JsonResponse({'success': True, 'message': 'Orders synchronized.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=500)
    return JsonResponse({'success': False, 'message': 'POST request required.'}, status=405)

@csrf_exempt
def sync_catalog_api(request):
    if request.method == 'POST':
        try:
            catalog = json.loads(request.body)
            if not isinstance(catalog, list):
                catalog = [catalog]
                
            for item in catalog:
                name = item.get('name', '').strip()
                if not name:
                    continue
                
                # If product is marked as deleted
                if item.get('deleted', False):
                    Product.objects.filter(name__iexact=name).delete()
                    continue
                
                # Get or create category
                category_name = item.get('adminCategory', item.get('category', 'Makeup')).strip()
                category, _ = Category.objects.get_or_create(
                    name=category_name,
                    defaults={'description': f'Diva Essence luxury {category_name.lower()} category.'}
                )
                
                # Details
                price = item.get('price', 0)
                sale_price = item.get('salePrice')
                if sale_price == "" or sale_price is None:
                    sale_price = None
                stock = item.get('stock', 18)
                description = item.get('description', '')
                badge = item.get('badge', '')
                rating = item.get('rating', 4.8)
                image_data = item.get('image', '')
                
                # Get existing or new product
                product, created = Product.objects.get_or_create(
                    name=name,
                    defaults={
                        'category': category,
                        'price': price,
                        'sale_price': sale_price,
                        'stock': stock,
                        'description': description,
                        'badge': badge,
                        'rating': rating,
                    }
                )
                
                if not created:
                    product.category = category
                    product.price = price
                    product.sale_price = sale_price
                    product.stock = stock
                    product.description = description
                    product.badge = badge
                    product.rating = rating
                
                # Decode image if base64 upload
                if image_data.startswith('data:image/'):
                    try:
                        format, imgstr = image_data.split(';base64,')
                        ext = format.split('/')[-1]
                        # Clean filename
                        safe_filename = f"{slugify(name)}.{ext}"
                        # Decode
                        decoded_file = ContentFile(base64.b64decode(imgstr), name=safe_filename)
                        product.image.save(safe_filename, decoded_file, save=False)
                    except Exception as img_err:
                        print(f"Error saving product image: {img_err}")
                elif image_data:
                    # If it's a URL path, e.g. "/media/products/...", we can keep it or let Django models handle it.
                    # If it contains "assets/", let's store it as is in our field if it's served as a static asset.
                    # If it's a media URL, clean it up to relative path.
                    if image_data.startswith('/media/'):
                        product.image = image_data.replace('/media/', '')
                    elif 'assets/user-images' in image_data:
                        # Since it's a static file path, we can store it directly in a custom CharField, 
                        # or keep it as is. If we use ImageField, storing static path could be problematic.
                        # However, we can map it to relative static paths, or we can copy/save it.
                        # Let's save the static path string in Django if possible, or keep it.
                        product.image = image_data
                
                product.save()
            return JsonResponse({'success': True, 'message': 'Catalog synchronized.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=500)
    return JsonResponse({'success': False, 'message': 'POST request required.'}, status=405)


def my_orders_api(request):
    """Returns the logged-in customer's orders, straight from the database
    (the source of truth), so status changes made by an admin are always
    reflected here, not just whatever is cached in the browser."""
    if not request.user.is_authenticated:
        return JsonResponse({'success': False, 'message': 'Please log in to view your orders.'}, status=401)

    customer = Customer.objects.filter(user=request.user).first()
    orders_qs = Order.objects.none()
    if customer:
        orders_qs = Order.objects.filter(customer=customer).prefetch_related('items').order_by('-created_at')

    orders_data = []
    for order in orders_qs:
        orders_data.append({
            'id': order.id,
            'display_id': f"#DE-{order.id}",
            'status': order.status,
            'payment_method': order.payment_method,
            'total_price': float(order.total_price),
            'address': order.address,
            'phone': order.phone,
            'created_at': order.created_at.isoformat(),
            'items': [
                {
                    'name': item.product_name,
                    'quantity': item.quantity,
                    'price': float(item.price),
                }
                for item in order.items.all()
            ],
        })

    return JsonResponse({'success': True, 'orders': orders_data})


@csrf_exempt
@staff_member_required(login_url='/admin/login/')
def update_order_status_api(request):
    """Lets a staff member (via the admin dashboard) update an order's status.
    Staff-only, since customers should never be able to mark their own order Delivered."""
    if request.method != 'POST':
        return JsonResponse({'success': False, 'message': 'POST request required.'}, status=405)
    try:
        data = json.loads(request.body)
        order_id = data.get('order_id')
        new_status = data.get('status', '').strip()

        valid_statuses = [choice[0] for choice in Order.STATUS_CHOICES]
        if new_status not in valid_statuses:
            return JsonResponse({'success': False, 'message': f'Status must be one of {valid_statuses}.'}, status=400)

        order = Order.objects.filter(id=order_id).first()
        if not order:
            return JsonResponse({'success': False, 'message': 'Order not found.'}, status=404)

        order.status = new_status
        order.save(update_fields=['status'])
        return JsonResponse({'success': True, 'message': f'Order #{order.id} marked as {new_status}.', 'status': new_status})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)


@csrf_exempt
def validate_coupon_api(request):
    """Validates a coupon code against the Coupon model (active + not expired)
    and returns the discount percentage so the frontend can apply it."""
    if request.method != 'POST':
        return JsonResponse({'success': False, 'message': 'POST request required.'}, status=405)
    try:
        data = json.loads(request.body)
        code = data.get('code', '').strip()
        if not code:
            return JsonResponse({'success': False, 'message': 'Enter a coupon code.'}, status=400)

        coupon = Coupon.objects.filter(code__iexact=code).first()
        if not coupon:
            return JsonResponse({'success': False, 'message': 'Invalid coupon code.'}, status=404)
        if not coupon.active:
            return JsonResponse({'success': False, 'message': 'This coupon is no longer active.'}, status=400)
        if coupon.expiry_date < timezone.now().date():
            return JsonResponse({'success': False, 'message': 'This coupon has expired.'}, status=400)

        return JsonResponse({
            'success': True,
            'message': f'Coupon applied: {coupon.discount_percentage}% off.',
            'code': coupon.code,
            'discount_percentage': coupon.discount_percentage,
        })
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)
