import os
import secrets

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
    
    # 1. Create the admin account (only if there is no superuser yet).
    #    Password comes from DIVA_ADMIN_PASSWORD; if it is not set, a random one is generated and printed once.
    if not User.objects.filter(is_superuser=True).exists():
        password = os.environ.get('DIVA_ADMIN_PASSWORD', '').strip()
        generated = not password
        if generated:
            password = secrets.token_urlsafe(12)
        username = os.environ.get('DIVA_ADMIN_USERNAME', 'admin').strip() or 'admin'
        User.objects.create_superuser(username, 'admin@divaessence.com', password, first_name='Diva Admin')
        print(f"Superuser '{username}' created.")
        if generated:
            print(f"  Generated password (shown once, change it with `python manage.py changepassword {username}`): {password}")
    else:
        print("A superuser already exists - not creating another.")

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
        ("Sunsilk Shampoo", "Haircare", 850, 18, "assets/photos/shampoo.jpg", 765, ""),
        ("Tresemme Shampoo", "Haircare", 1250, 18, "assets/photos/shampoo.jpg", None, ""),
        ("Coconut Hair Oil", "Haircare", 650, 18, "assets/photos/hair-oil.jpg", None, ""),
        
        # Skincare
        ("CeraVe Sunblock", "Skincare", 4200, 18, "assets/photos/sunscreen-cerave.jpg", None, ""),
        ("Rivaj Sunblock", "Skincare", 750, 18, "assets/products/rivaj-sunblock.svg", 675, ""),
        ("Beauty of Joseon Skincare", "Skincare", 6200, 18, "assets/photos/beauty-set.jpg", None, ""),
        ("Aloe Vera Herbal Gel", "Skincare", 550, 18, "assets/photos/aloe-gel.jpg", None, ""),
        ("Face Serum Set", "Skincare", 1850, 18, "assets/photos/serum-dropper.jpg", 1665, ""),
        ("Skincare Essentials Set", "Skincare", 3200, 18, "assets/photos/skincare-set.jpg", None, ""),
        ("Cleansing Face Mask", "Skincare", 950, 18, "assets/photos/glow-face-mask.jpg", None, ""),
        ("Mud Face Mask", "Skincare", 850, 18, "assets/photos/mud-mask.jpg", 765, ""),
        ("Peel-Off Face Mask", "Skincare", 900, 18, "assets/photos/clay-tube.jpg", None, ""),
        ("Lip Sleeping Mask", "Skincare", 1450, 24, "assets/photos/lip-sleeping-mask.jpg", None, ""),
        ("Vaseline Lip Therapy", "Skincare", 480, 24, "assets/photos/lip-balm.jpg", 432, ""),
        
        # Makeup
        ("Miss Rose Beige 1 Foundation", "Makeup", 1850, 18, "assets/photos/foundation-pump.jpg", 1665, ""),
        ("Miss Rose Natural Foundation", "Makeup", 1850, 18, "assets/photos/foundation-gold.jpg", None, ""),
        ("Natural Foundation", "Makeup", 1550, 18, "assets/photos/foundation-pump.jpg", None, ""),
        ("Beige 1 Foundation", "Makeup", 1600, 18, "assets/photos/foundation-gold.jpg", None, ""),
        ("Kashees Foundation", "Makeup", 3500, 18, "assets/photos/foundation-pump.jpg", None, ""),
        ("Kashees Natural Foundation", "Makeup", 3500, 18, "assets/photos/foundation-gold.jpg", None, ""),
        ("MARS Foundation", "Makeup", 1950, 18, "assets/photos/foundation-pump.jpg", 1755, ""),
        ("Miss Rose Matte Ivory Foundation", "Makeup", 1850, 18, "assets/photos/foundation-gold.jpg", None, ""),
        ("BB Cream", "Makeup", 1250, 18, "assets/photos/bb-cream.jpg", 1125, ""),
        ("Beige 1 BB Cream", "Makeup", 1250, 18, "assets/photos/bb-cream.jpg", None, ""),
        ("Beige 2 BB Cream", "Makeup", 1250, 18, "assets/photos/bb-cream.jpg", None, ""),
        ("Natural BB Cream", "Makeup", 1250, 18, "assets/photos/bb-cream.jpg", None, ""),
        ("Liquid Concealer", "Makeup", 950, 18, "assets/photos/concealer.jpg", None, ""),
        ("Cossy Primer", "Makeup", 1150, 18, "assets/photos/primer.jpg", 1035, ""),
        ("Makeup Fixer", "Makeup", 1050, 18, "assets/photos/setting-spray.jpg", None, ""),
        ("MAC Red Lipstick", "Makeup", 4200, 24, "assets/photos/lipstick-red.jpg", None, ""),
        ("MAC Red Matte Lipstick", "Makeup", 4500, 24, "assets/photos/lipstick-matte-red.jpg", 4050, ""),
        ("MAC Maroon Lipstick", "Makeup", 4200, 24, "assets/photos/lipstick-maroon.jpg", None, ""),
        ("Rosy Pink Lipstick", "Makeup", 850, 24, "assets/photos/lipstick-rosy-pink.jpg", None, ""),
        ("Rosy Red Lipstick", "Makeup", 850, 24, "assets/photos/lipstick-rosy-red.jpg", 765, ""),
        ("Miss Rose Nude Pink Lipstick", "Makeup", 950, 24, "assets/photos/lipstick-nude-pink.jpg", None, ""),
        ("Miss Rose Skin Tone Lipstick", "Makeup", 950, 24, "assets/photos/lipstick-skin.jpg", None, ""),
        ("Miss Rose Brown Matte Lipstick", "Makeup", 950, 24, "assets/photos/lipstick-brown-matte.jpg", 855, ""),
        ("Huda Brown Lipstick", "Makeup", 5200, 24, "assets/photos/lipstick-brown.jpg", None, ""),
        ("Huda Brown Shade Lipstick", "Makeup", 5200, 24, "assets/photos/lipstick-brown-shade.jpg", None, ""),
        ("Huda Pink Fly Lipstick", "Makeup", 5200, 24, "assets/photos/lipstick-pink.jpg", 4680, ""),
        ("Huda Skin Shade Lipstick", "Makeup", 5200, 24, "assets/photos/lipstick-nude.jpg", None, ""),
        ("MAC Pink Lip Gloss", "Makeup", 3800, 24, "assets/photos/gloss-pink.jpg", None, ""),
        ("MAC Glossy Brown Lip Gloss", "Makeup", 3800, 24, "assets/photos/gloss-nude.jpg", 3420, ""),
        ("Huda Red Berry Lip Gloss", "Makeup", 4600, 24, "assets/photos/gloss-berry.jpg", None, ""),
        ("Huda Velvet Brown Lip Gloss", "Makeup", 4600, 24, "assets/photos/gloss-velvet.jpg", 4140, ""),
        ("ELF Waterproof Liner", "Makeup", 1650, 18, "assets/photos/eyeliner.jpg", None, ""),
        ("NYX Epic Ink Liner", "Makeup", 2100, 18, "assets/photos/eyeliner.jpg", None, ""),
        ("L'Oreal Liner", "Makeup", 2200, 18, "assets/photos/eyeliner.jpg", None, ""),
        ("MAC Eyeliner", "Makeup", 3900, 18, "assets/photos/eyeliner.jpg", None, ""),
        ("Matte Eyeliner", "Makeup", 950, 18, "assets/photos/eyeliner.jpg", 855, ""),
        ("High Volume Mascara", "Makeup", 1450, 18, "assets/photos/mascara.jpg", None, ""),
        ("MAC Lash Waterproof Mascara", "Makeup", 4300, 18, "assets/photos/mascara.jpg", 3870, ""),
        ("MARS Mascara", "Makeup", 1250, 18, "assets/photos/mascara.jpg", None, ""),
        ("NARS Mascara", "Makeup", 6200, 18, "assets/photos/mascara.jpg", None, ""),
        
        # Perfumes
        ("Dior Perfume", "Perfumes", 28500, 10, "assets/photos/perfume-black.jpg", None, ""),
        ("J. Perfumes", "Perfumes", 4500, 10, "assets/photos/perfume-frost.jpg", 4050, ""),
        ("Janan Intense Perfume", "Perfumes", 5200, 10, "assets/photos/perfume-plum.jpg", None, ""),
        ("Janan J. Perfume", "Perfumes", 4800, 10, "assets/photos/perfume-green.jpg", None, ""),
        ("Zara Perfume", "Perfumes", 9800, 10, "assets/photos/perfume-gold.jpg", 8820, ""),
        
        # More everyday brands
        ("Hydrogel Under Eye Patches", "Skincare", 1350, 20, "assets/photos/eye-patches.jpg", None, "Cooling hydrogel under-eye patches that hydrate, depuff and brighten tired eyes."),
        ("Pantene Pro-V Conditioner", "Haircare", 1150, 20, "assets/products/pantene-pro-v-conditioner.svg", None, "Daily conditioner that detangles, softens and seals in moisture for smooth, manageable hair."),
        ("Garnier Fructis Shampoo", "Haircare", 890, 24, "assets/photos/shampoo.jpg", 800, "Fortifying shampoo with fruit extracts that cleanses gently and leaves hair visibly stronger."),
        ("Dove Intense Repair Hair Mask", "Haircare", 1650, 16, "assets/photos/hair-mask-open.jpg", None, "Deep-conditioning hair mask that repairs dry, damaged strands in just a few minutes."),
        ("Elvive Argan Hair Serum", "Haircare", 1450, 18, "assets/photos/hair-serum.jpg", 1300, "Lightweight argan serum that tames frizz and adds a glossy, salon-smooth finish."),
        ("Nivea Soft Moisturizing Cream", "Skincare", 650, 30, "assets/photos/face-cream.jpg", None, "Light, fast-absorbing moisturizing cream for face, hands and body with jojoba oil and vitamin E."),
        ("Neutrogena Hydro Boost Moisturizer", "Skincare", 4800, 12, "assets/photos/face-cream.jpg", 4320, "Water-gel moisturizer with hyaluronic acid for 24-hour hydration that feels weightless."),
        ("Garnier Vitamin C Face Serum", "Skincare", 1750, 22, "assets/photos/serum-hydrating.jpg", None, "Brightening serum with 3.5% vitamin C that fades dark spots and boosts everyday glow."),
        ("The Ordinary Niacinamide Serum", "Skincare", 2450, 14, "assets/photos/serum-balancing.jpg", None, "High-strength niacinamide and zinc serum that helps refine pores and balance oily skin."),
        ("Cetaphil Gentle Skin Cleanser", "Skincare", 2850, 15, "assets/photos/cleanser.jpg", None, "Soap-free gentle cleanser that removes dirt and makeup without drying, ideal for sensitive skin."),
        ("Simple Soothing Facial Toner", "Skincare", 1450, 20, "assets/products/simple-soothing-facial-toner.svg", 1305, "Alcohol-free toner that refreshes and calms skin while preparing it for serum and moisturizer."),
        ("Vitamin E Body Lotion", "Skincare", 990, 26, "assets/products/vitamin-e-body-lotion.svg", None, "Rich body lotion with vitamin E that keeps skin soft and nourished all day."),
        ("Maybelline Fit Me Foundation", "Makeup", 2350, 20, "assets/photos/foundation-pump.jpg", 2115, "Lightweight matte foundation that blurs pores and controls shine for a natural, seamless finish."),
        ("L'Oreal Infallible Foundation", "Makeup", 3400, 14, "assets/photos/foundation-gold.jpg", None, "Long-wear foundation with a breathable, fresh-skin finish that lasts up to 24 hours."),
        ("Maybelline Compact Powder", "Makeup", 1250, 28, "assets/photos/compact-powder.jpg", None, "Pressed compact powder that sets makeup and keeps shine away, with a mirror for touch-ups."),
        ("Sugar Pop Blush", "Makeup", 1650, 18, "assets/photos/blush-pink.jpg", 1485, "Silky pressed blush in a flattering rose shade that gives cheeks a soft, natural flush."),
        ("Nude Rose Eyeshadow Palette", "Makeup", 3200, 12, "assets/photos/eyeshadow.jpg", None, "Six blendable matte and shimmer shades in warm rose-nude tones for day to night eye looks."),
        ("Maybelline Lash Sensational Mascara", "Makeup", 2450, 22, "assets/photos/mascara.jpg", None, "Fanning brush separates and lifts every lash for full, layered volume without clumps."),
        ("Lakme Kohl Kajal", "Makeup", 650, 35, "assets/photos/eyeliner.jpg", 585, "Smudge-proof, deep black kajal that glides on smoothly and lasts through the day."),
        ("Maybelline Creamy Matte Lipstick", "Makeup", 1850, 24, "assets/photos/lipstick-berry.jpg", None, "Creamy matte lipstick with rich pigment and a comfortable, non-drying finish."),
        ("Amber Oud Perfume", "Perfumes", 7500, 10, "assets/photos/perfume-gold.jpg", 6750, "Warm amber and oud with soft vanilla; a deep, long-lasting evening fragrance."),
        ("Rose Musk Perfume", "Perfumes", 5400, 10, "assets/photos/perfume-pink.jpg", None, "Fresh Damask rose layered over clean white musk for a soft, feminine everyday scent."),
        ("Vanilla Noir Perfume", "Perfumes", 6200, 10, "assets/photos/perfume-black.jpg", None, "Creamy vanilla bean, tonka and dark woods; a sweet, sensual signature scent."),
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

    # (No fake orders are seeded: the dashboard shows real orders only.)
    print("Database seeding completed successfully!")

if __name__ == '__main__':
    seed()
