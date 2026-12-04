import json
import re
import base64
import os
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.admin.views.decorators import staff_member_required
from decimal import Decimal, ROUND_HALF_UP

from django.db import transaction
from django.db.models import F
from django.templatetags.static import static
from django.views.decorators.csrf import csrf_exempt, ensure_csrf_cookie
from django.views.decorators.http import require_POST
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

def _product_image_url(product):
    if not product.image:
        return static('assets/products/skincare-essentials-set.svg')
    name = product.image.name
    if 'assets/' in name:
        return static(name)
    return product.image.url


@ensure_csrf_cookie
def index_view(request):
    products = Product.objects.select_related('category').order_by('id')
    catalog = [
        {
            'id': p.pk,
            'name': p.name,
            'section': p.section,
            'adminCategory': p.category.name,
            'price': float(p.price),
            'salePrice': float(p.sale_price) if p.sale_price is not None else None,
            'stock': p.stock,
            'rating': p.rating,
            'badge': p.badge,
            'description': p.description,
            'image': _product_image_url(p),
        }
        for p in products
    ]
    context = {
        'catalog': catalog,
        'reviews': Review.objects.order_by('-created_at')[:6],
        'store_settings': StoreSetting.get_settings(),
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

def logout_api(request):
    logout(request)
    return JsonResponse({'success': True, 'message': 'Logged out.'})

PHONE_RE = re.compile(r'^(\+92|0)?3\d{9}$')
MAX_LINES = 50
MAX_QTY = 99


def _resolve_coupon(code):
    """Returns (coupon, error_message)."""
    code = (code or '').strip()
    if not code:
        return None, None
    coupon = Coupon.objects.filter(code__iexact=code).first()
    if not coupon:
        return None, 'Invalid coupon code.'
    if not coupon.active:
        return None, 'This coupon is no longer active.'
    if coupon.expiry_date < timezone.localdate():
        return None, 'This coupon has expired.'
    return coupon, None


def _order_error(message, status=400):
    return JsonResponse({'success': False, 'message': message}, status=status)


@require_POST
def create_order_api(request):
    """Creates an order. The client only says WHAT it wants (product ids + quantities) and WHO
    it is for; price, discount, total, status and the order number are all decided here."""
    try:
        data = json.loads(request.body or b'{}')
    except ValueError:
        return _order_error('Invalid request.')
    if not isinstance(data, dict):
        return _order_error('Invalid request.')

    name = str(data.get('name', '')).strip()
    phone = re.sub(r'[\s-]', '', str(data.get('phone', '')))
    address = str(data.get('address', '')).strip()
    if not re.match(r"^[A-Za-z][A-Za-z .'-]{1,59}$", name):
        return _order_error('Please enter a valid name.')
    if not PHONE_RE.match(phone):
        return _order_error('Please enter a valid Pakistani mobile number.')
    if len(address) < 10 or len(address) > 500:
        return _order_error('Please enter a complete address.')

    raw_items = data.get('items')
    if not isinstance(raw_items, list) or not raw_items or len(raw_items) > MAX_LINES:
        return _order_error('Your cart is empty.')
    wanted = {}
    for line in raw_items:
        try:
            pid = int(line.get('id'))
            qty = int(line.get('quantity'))
        except (AttributeError, TypeError, ValueError):
            return _order_error('Invalid cart item.')
        if qty < 1 or qty > MAX_QTY:
            return _order_error('Invalid quantity.')
        wanted[pid] = wanted.get(pid, 0) + qty
    if any(q > MAX_QTY for q in wanted.values()):
        return _order_error('Invalid quantity.')

    coupon, coupon_error = _resolve_coupon(data.get('coupon_code'))
    if coupon_error:
        return _order_error(coupon_error)

    with transaction.atomic():
        products = {p.pk: p for p in Product.objects.select_for_update().filter(pk__in=wanted.keys())}
        if len(products) != len(wanted):
            return _order_error('One of the products in your cart is no longer available.', 409)
        subtotal = Decimal('0')
        for pid, qty in wanted.items():
            product = products[pid]
            if product.stock < qty:
                left = max(product.stock, 0)
                return _order_error(f'Only {left} of {product.name} left in stock.' if left else f'{product.name} is out of stock.', 409)
            subtotal += product.current_price * qty

        discount = Decimal('0')
        if coupon:
            discount = (subtotal * coupon.discount_percentage / Decimal(100)).quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        total = max(subtotal - discount, Decimal('0'))

        customer = None
        if request.user.is_authenticated:
            customer = Customer.objects.filter(user=request.user).first()

        order = Order.objects.create(
            customer=customer,
            customer_name=name,
            phone=phone,
            address=address,
            payment_method='COD',
            status='Pending',
            total_price=total,
            coupon_code=coupon.code if coupon else '',
            discount_amount=discount,
        )
        for pid, qty in wanted.items():
            product = products[pid]
            OrderItem.objects.create(order=order, product=product, product_name=product.name,
                                     quantity=qty, price=product.current_price)
            Product.objects.filter(pk=pid).update(stock=F('stock') - qty)

    return JsonResponse({'success': True, 'order': {
        'id': order.id,
        'display_id': order.display_id,
        'status': order.status,
        'total': float(order.total_price),
        'discount': float(order.discount_amount),
    }}, status=201)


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
                    elif image_data.startswith('assets/') or 'assets/products' in image_data:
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


@staff_member_required(login_url='/admin/login/')
def admin_orders_api(request):
    """Live order feed for the admin dashboard, straight from the database (newest first)."""
    orders = Order.objects.all().prefetch_related('items').order_by('-created_at', '-id')
    data = []
    for order in orders:
        data.append({
            'id': order.id,
            'display_id': f"#DE-{order.id}",
            'customer': order.customer_name,
            'phone': order.phone,
            'address': order.address,
            'payment': order.payment_method,
            'status': order.status,
            'total': float(order.total_price),
            'created_at': order.created_at.isoformat(),
            'items': [
                {'name': i.product_name, 'quantity': i.quantity, 'price': float(i.price)}
                for i in order.items.all()
            ],
        })
    return JsonResponse({'success': True, 'orders': data})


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


def validate_coupon_api(request):
    """Checks a coupon code so the cart can preview the discount (the server re-checks it at checkout)."""
    if request.method != 'POST':
        return JsonResponse({'success': False, 'message': 'POST request required.'}, status=405)
    try:
        data = json.loads(request.body or b'{}')
    except ValueError:
        return JsonResponse({'success': False, 'message': 'Invalid request.'}, status=400)
    code = str(data.get('code', '')).strip()
    if not code:
        return JsonResponse({'success': False, 'message': 'Enter a coupon code.'}, status=400)
    coupon, error = _resolve_coupon(code)
    if error:
        return JsonResponse({'success': False, 'message': error}, status=404 if error.startswith('Invalid') else 400)
    return JsonResponse({
        'success': True,
        'message': f'Coupon applied: {coupon.discount_percentage}% off.',
        'code': coupon.code,
        'discount_percentage': coupon.discount_percentage,
    })
