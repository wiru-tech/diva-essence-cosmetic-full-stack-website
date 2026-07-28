import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'diva_essence.settings')
django.setup()

from django.contrib.auth.models import User
from products.models import Category, Product
from orders.models import Order, OrderItem
from reviews.models import Review
from coupons.models import Coupon
from dashboard.models import StoreSetting
from django.utils.timezone import now

def seed():
    print("Seeding database...")
    
    # 1. Create default superuser
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@divaessence.com', 'admin123', first_name='Diva Admin')
        print("Superuser created (admin / admin123)")
    
    # 2. Create store settings
    settings = StoreSetting.get_settings()
    settings.store_name = "Diva Essence"
    settings.email = "hello@divaessence.example"
    settings.phone = "+92 300 1234567"
    settings.address = "Diva Essence Luxury Atelier, Lahore, Pakistan"
    settings.admin_name = "Diva Admin"
    settings.admin_email = "admin@divaessence.com"
    settings.save()
    print("Store settings initialized.")

    # 3. Create categories
    categories_data = {
        "Haircare": "Shampoo and hair oil",
        "Skincare": "Sunblock, masks, serums, lip care",
        "Makeup": "Foundation, lipsticks, gloss, eyeliner, mascara",
        "Perfumes": "Only uploaded perfume products"
    }
    
    categories = {}
    for name, desc in categories_data.items():
        cat, _ = Category.objects.get_or_create(name=name, defaults={'description': desc})
        categories[name] = cat
        print(f"Category '{name}' verified.")

    # 4. Products data list
    products_list = [
        # Haircare
        ("Sunsilk Shampoo", "Haircare", 850, 18, "assets/user-images/images website__sunsilk shampo.jpg", 765, ""),
        ("Tresemme Shampoo", "Haircare", 1250, 18, "assets/user-images/images website__tresemme shampo.jpg", None, ""),
        ("Coconut Hair Oil", "Haircare", 650, 18, "assets/user-images/images website__coconut oil haircare.jpg", None, ""),
        
        # Skincare
        ("CeraVe Sunblock", "Skincare", 4200, 18, "assets/user-images/images website__cera ve sunblock.jpg", None, ""),
        ("Rivaj Sunblock", "Skincare", 750, 18, "assets/user-images/images website__rivaj sunblock.jpg", 675, ""),
        ("Beauty of Joseon Skincare", "Skincare", 6200, 18, "assets/user-images/images website__joseon skin care.jpg", None, ""),
        ("Aloe Vera Herbal Gel", "Skincare", 550, 18, "assets/user-images/images website__herbal gel alo vera.jpg", None, ""),
        ("Face Serum Set", "Skincare", 1850, 18, "assets/user-images/images website__face serums.jpg", 1665, ""),
        ("Skincare Essentials Set", "Skincare", 3200, 18, "assets/user-images/images website__skin care items.jpg", None, ""),
        ("Cleansing Face Mask", "Skincare", 950, 18, "assets/user-images/images website__face mask claning.jpg", None, ""),
        ("Mud Face Mask", "Skincare", 850, 18, "assets/user-images/images website__mud mask.jpg", 765, ""),
        ("Peel-Off Face Mask", "Skincare", 900, 18, "assets/user-images/images website__pell of face mask.jpg", None, ""),
        ("Lip Sleeping Mask", "Skincare", 1450, 24, "assets/user-images/images website__lips mask.jpg", None, ""),
        ("Vaseline Lip Therapy", "Skincare", 480, 24, "assets/user-images/images website__vaseline for lips.jpg", 432, ""),
        
        # Makeup
        ("Miss Rose Beige 1 Foundation", "Makeup", 1850, 18, "assets/user-images/images website__miss rose beige 1 foundation.jpeg", 1665, ""),
        ("Miss Rose Natural Foundation", "Makeup", 1850, 18, "assets/user-images/images website__miss rose natural foundation.jpeg", None, ""),
        ("Natural Foundation", "Makeup", 1550, 18, "assets/user-images/images website__natural foundation.jpeg", None, ""),
        ("Beige 1 Foundation", "Makeup", 1600, 18, "assets/user-images/images website__beige 1 foundation.jpeg", None, ""),
        ("Kashees Foundation", "Makeup", 3500, 18, "assets/user-images/images website__kashees foundation.jpeg", None, ""),
        ("Kashees Natural Foundation", "Makeup", 3500, 18, "assets/user-images/images website__kahees foundation natural.jpeg", None, ""),
        ("MARS Foundation", "Makeup", 1950, 18, "assets/user-images/images website__mars foundation.jpeg", 1755, ""),
        ("Miss Rose Matte Ivory Foundation", "Makeup", 1850, 18, "assets/user-images/images website__miss rose matte ovary.jpeg", None, ""),
        ("BB Cream", "Makeup", 1250, 18, "assets/user-images/images website__bb cream.jpeg", 1125, ""),
        ("Beige 1 BB Cream", "Makeup", 1250, 18, "assets/user-images/images website__beige 1 bb cream.jpeg", None, ""),
        ("Beige 2 BB Cream", "Makeup", 1250, 18, "assets/user-images/images website__beige 2 bb cream.jpeg", None, ""),
        ("Natural BB Cream", "Makeup", 1250, 18, "assets/user-images/images website__natural bb cream.jpeg", None, ""),
        ("Liquid Concealer", "Makeup", 950, 18, "assets/user-images/images website__concealer liquid.jpeg", None, ""),
        ("Cossy Primer", "Makeup", 1150, 18, "assets/user-images/images website__cossy primer.jpeg", 1035, ""),
        ("Makeup Fixer", "Makeup", 1050, 18, "assets/user-images/images website__makeup fixer.jpeg", None, ""),
        ("MAC Red Lipstick", "Makeup", 4200, 24, "assets/user-images/images website__mac red lispstick.jpeg", None, ""),
        ("MAC Red Matte Lipstick", "Makeup", 4500, 24, "assets/user-images/images website__mac red matte lipstick.jpeg", 4050, ""),
        ("MAC Maroon Lipstick", "Makeup", 4200, 24, "assets/user-images/images website__mac mehroon lipstick.jpeg", None, ""),
        ("Rosy Pink Lipstick", "Makeup", 850, 24, "assets/user-images/images website__rosy pink lipstick.jpeg", None, ""),
        ("Rosy Red Lipstick", "Makeup", 850, 24, "assets/user-images/images website__rosy red lipstick.jpeg", 765, ""),
        ("Miss Rose Nude Pink Lipstick", "Makeup", 950, 24, "assets/user-images/images website__miss rose nude pink lipstick.jpeg", None, ""),
        ("Miss Rose Skin Tone Lipstick", "Makeup", 950, 24, "assets/user-images/images website__miss rose skin lipstick.jpeg", None, ""),
        ("Miss Rose Brown Matte Lipstick", "Makeup", 950, 24, "assets/user-images/images website__miss rose brown matte lipstick.jpeg", 855, ""),
        ("Huda Brown Lipstick", "Makeup", 5200, 24, "assets/user-images/images website__hudas brown lipstick.jpeg", None, ""),
        ("Huda Brown Shade Lipstick", "Makeup", 5200, 24, "assets/user-images/images website__hudas brown shade lipstick.jpeg", None, ""),
        ("Huda Pink Fly Lipstick", "Makeup", 5200, 24, "assets/user-images/images website__hudas pink fly lipstick.jpeg", 4680, ""),
        ("Huda Skin Shade Lipstick", "Makeup", 5200, 24, "assets/user-images/images website__hudas skin sade.jpeg", None, ""),
        ("MAC Pink Lip Gloss", "Makeup", 3800, 24, "assets/user-images/images website__mac pink gloose.jpeg", None, ""),
        ("MAC Glossy Brown Lip Gloss", "Makeup", 3800, 24, "assets/user-images/images website__mac glossy brown gloose.jpeg", 3420, ""),
        ("Huda Red Berry Lip Gloss", "Makeup", 4600, 24, "assets/user-images/images website__hudas red berry gloose.jpeg", None, ""),
        ("Huda Velvet Brown Lip Gloss", "Makeup", 4600, 24, "assets/user-images/images website__hudas velvet beown glosse.jpeg", 4140, ""),
        ("ELF Waterproof Liner", "Makeup", 1650, 18, "assets/user-images/images website__elf water proof liner.jpeg", None, ""),
        ("NYX Epic Ink Liner", "Makeup", 2100, 18, "assets/user-images/images website__epic ink liner.jpeg", None, ""),
        ("L'Oreal Liner", "Makeup", 2200, 18, "assets/user-images/images website__loreal liner.jpeg", None, ""),
        ("MAC Eyeliner", "Makeup", 3900, 18, "assets/user-images/images website__mac eyeliner.jpeg", None, ""),
        ("Matte Eyeliner", "Makeup", 950, 18, "assets/user-images/images website__matte eyeliner.jpeg", 855, ""),
        ("High Volume Mascara", "Makeup", 1450, 18, "assets/user-images/images website__high maskra.jpeg", None, ""),
        ("MAC Lash Waterproof Mascara", "Makeup", 4300, 18, "assets/user-images/images website__mac lash water proof.jpeg", 3870, ""),
        ("MARS Mascara", "Makeup", 1250, 18, "assets/user-images/images website__mars maskara.jpeg", None, ""),
        ("NARS Mascara", "Makeup", 6200, 18, "assets/user-images/images website__nars maskara.jpeg", None, ""),
        
        # Perfumes
        ("Dior Perfume", "Perfumes", 28500, 10, "assets/user-images/images website__dior perfume.jpg", None, ""),
        ("J. Perfumes", "Perfumes", 4500, 10, "assets/user-images/images website__j. perfumes.jpg", 4050, ""),
        ("Janan Intense Perfume", "Perfumes", 5200, 10, "assets/user-images/images website__janan intense perfumes.jpg", None, ""),
        ("Janan J. Perfume", "Perfumes", 4800, 10, "assets/user-images/images website__janan j.perfume.jpg", None, ""),
        ("Zara Perfume", "Perfumes", 9800, 10, "assets/user-images/images website__zara perfume.jpg", 8820, ""),
    ]

    for name, cat_name, price, stock, image_path, sale_price, desc in products_list:
        cat = categories[cat_name]
        p, created = Product.objects.get_or_create(
            name=name,
            defaults={
                'category': cat,
                'price': price,
                'sale_price': sale_price,
                'stock': stock,
                'image': image_path,
                'description': desc or f"A refined {cat_name.lower()} essential from Diva Essence, created for a soft luxury ritual and an elevated everyday finish.",
                'badge': "Sale" if sale_price else ""
            }
        )
        if created:
            print(f"Product '{name}' created.")

    # 5. Seed default reviews
    reviews_data = [
        ("Amara S.", "Diva Essence Parfum", 5, "Beautiful scent and premium packaging."),
        ("Nadia K.", "Cloud Rose Face Mask", 5, "My skin looks fresh and soft."),
        ("Leah M.", "Diva Satin Lipstick", 4, "Elegant shade and smooth finish.")
    ]
    for c_name, p_name, rating, comment in reviews_data:
        Review.objects.get_or_create(
            customer_name=c_name,
            product_name=p_name,
            defaults={'rating': rating, 'comment': comment}
        )
    print("Default reviews seeded.")

    # 6. Seed mock orders
    orders_data = [
        ("#DE-1028", "Amara S.", "Paid", "Pending", 12450, "0300-1112222", "Lahore, Punjab"),
        ("#DE-1027", "Nadia K.", "Paid", "Shipped", 8750, "0321-4445555", "Karachi, Sindh"),
        ("#DE-1026", "Leah M.", "COD", "Delivered", 21900, "0333-7778889", "Islamabad, ICT"),
        ("#DE-1025", "Mira A.", "Refunded", "Cancelled", 4850, "0345-9990000", "Peshawar, KPK"),
        ("#DE-1024", "Sana R.", "Paid", "Delivered", 15600, "0312-3334444", "Multan, Punjab"),
    ]
    
    for id_str, name, payment, status, total, phone, address in orders_data:
        clean_id = int(id_str.replace("#DE-", ""))
        if not Order.objects.filter(id=clean_id).exists():
            order = Order.objects.create(
                id=clean_id,
                customer_name=name,
                phone=phone,
                address=address,
                payment_method=payment,
                status=status,
                total_price=total
            )
            # Create a mock order item for each
            OrderItem.objects.create(
                order=order,
                product_name="Diva Essence Beauty Product",
                quantity=1,
                price=total
            )
    print("Fallback orders seeded.")
    print("Database seeding completed successfully!")

if __name__ == '__main__':
    seed()
