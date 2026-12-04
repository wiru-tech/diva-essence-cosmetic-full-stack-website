"""Cuts the product photos (including the collages) into one square image per product shot.

Run from the project root:
    venv\\Scripts\\python tools\\import_photos.py            # crop into assets/photos/
    venv\\Scripts\\python tools\\import_photos.py --apply    # also point the products at them

Source photos are read from the ../photos folder next to the project.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(os.path.dirname(ROOT), "photos")
OUT = os.path.join(ROOT, "assets", "photos")
P = "Gemini_Generated_Image_"


def grid(col, row):
    """One tile of the 4 x 3 makeup collage."""
    x, y = col * 600 + 4, int(row * 597.33) + 4
    return (x, y, x + 589, y + 589)


MAKEUP = P + "4rs8cg4rs8cg4rs8.jpg"
SKIN = P + "i6215hi6215hi621.jpg"
QUAD = P + "ju836wju836wju83.jpg"
GROUP = P + "ki6x8aki6x8aki6x.jpg"

CROPS = {
    # makeup collage
    "blush-plum": (MAKEUP, grid(0, 0)),
    "blush-pink": (MAKEUP, grid(1, 0)),
    "foundation-pump": (MAKEUP, grid(2, 0)),
    "eyeliner": (MAKEUP, grid(3, 0)),
    "primer": (MAKEUP, grid(0, 1)),
    "mascara": (MAKEUP, grid(1, 1)),
    "lipstick": (MAKEUP, grid(2, 1)),
    "eyeshadow": (MAKEUP, grid(3, 1)),
    "serum-amber": (MAKEUP, grid(0, 2)),
    "bb-cream": (MAKEUP, grid(1, 2)),
    "foundation-gold": (MAKEUP, grid(2, 2)),
    "setting-spray": (MAKEUP, grid(3, 2)),
    # skincare collage
    "serum-peach": (SKIN, (2, 30, 348, 376)),
    "face-cream": (SKIN, (456, 1, 747, 292)),
    "cleanser": (SKIN, (852, 60, 1198, 406)),
    "mud-mask": (SKIN, (356, 342, 595, 581)),
    "sheet-mask": (SKIN, (604, 328, 846, 570)),
    "shampoo": (SKIN, (1, 468, 393, 860)),
    "hair-mask-open": (SKIN, (806, 496, 1198, 888)),
    # four-up collage
    "serum-dropper": (QUAD, (90, 2, 534, 446)),
    "hair-serum": (QUAD, (680, 2, 1124, 446)),
    "face-mask": (QUAD, (112, 452, 556, 896)),
    "hair-mask": (QUAD, (676, 452, 1120, 896)),
    # group shot
    "compact-powder": (GROUP, (684, 372, 992, 680)),
    "lipstick-nude": (GROUP, (930, 330, 1236, 636)),
    "skincare-set": (GROUP, (170, 140, 790, 760)),
    "beauty-set": (GROUP, (90, 28, 830, 768)),
    # lip gloss, mask and serum photos (one product per file, full resolution)
    "clay-tube": (P + "1cz4v91cz4v91cz4.jpg", (308, 0, 1076, 768)),
    "gloss-nude": (P + "bi2hbjbi2hbjbi2h.jpg", (344, 0, 1112, 768)),
    "glow-face-mask": (P + "e8b1z9e8b1z9e8b1.jpg", (316, 0, 1084, 768)),
    "serum-balancing": (P + "emekmhemekmhemek.jpg", (320, 0, 1088, 768)),
    "gloss-pink": (P + "jo652mjo652mjo65.jpg", (508, 0, 1276, 768)),
    "gloss-velvet": (P + "m31swhm31swhm31s.jpg", (332, 0, 1100, 768)),
    "gloss-berry": (P + "m31swhm31swhm31s.jpg", (270, 220, 818, 768)),
    "serum-hydrating": (P + "pfrf9rpfrf9rpfrf.jpg", (316, 0, 1084, 768)),
    "eye-patches": (P + "q80rv9q80rv9q80r.jpg", (214, 0, 982, 768)),
    "concealer": (P + "tgc9rltgc9rltgc9.jpg", (431, 0, 1199, 768)),
    "aloe-gel": (P + "ls6y35ls6y35ls6y.jpg", (305, 0, 1073, 768)),
    "sunscreen-cerave": (P + "jh8fbyjh8fbyjh8f.jpg", (155, 0, 1051, 896)),
    "lip-sleeping-mask": (P + "qeb8l7qeb8l7qeb8.jpg", (342, 68, 1042, 768)),
    "lip-balm": (P + "181fdx181fdx181f.jpg", (342, 40, 1042, 740)),
    # single shots
    "perfume-pink": (P + "9a57vb9a57vb9a57.jpg", (607, 0, 2143, 1536)),
    "perfume-gold": (P + "9a57vb9a57vb9a57 (1).jpg", (157, 0, 1053, 896)),
    "perfume-plum": (P + "9a57vb9a57vb9a57 (2).jpg", (281, 0, 1049, 768)),
    "perfume-frost": (P + "9a57vb9a57vb9a57 (3).jpg", (0, 190, 896, 1086)),
    "perfume-black": (P + "9a57vb9a57vb9a57 (4).jpg", (152, 0, 1048, 896)),
    "perfume-green": (P + "9a57vb9a57vb9a57 (5).jpg", (0, 150, 896, 1046)),
    "hair-oil": (P + "hbnwlwhbnwlwhbnw.jpg", (0, 180, 896, 1076)),
}

# Lipstick shades: the bullet in the "lipstick" crop is recoloured so each shade looks different.
SHADES = {
    "red": (176, 24, 40), "matte-red": (140, 14, 24), "maroon": (104, 22, 48), "rosy-pink": (208, 82, 126),
    "rosy-red": (190, 44, 66), "nude-pink": (194, 118, 128), "skin": (180, 114, 96), "brown-matte": (126, 66, 52),
    "brown": (108, 54, 44), "brown-shade": (146, 84, 64), "pink": (222, 74, 122), "nude": (184, 122, 108),
    "berry": (146, 34, 62),
}
# Outline of the lipstick bullet inside the 589px "lipstick" crop.
BULLET = [(296, 70), (318, 80), (336, 108), (336, 208), (266, 208), (266, 122), (274, 96)]


def recolour_lipstick(base, rgb):
    mask = Image.new("L", base.size, 0)
    ImageDraw.Draw(mask).polygon(BULLET, fill=255)
    px, mk = base.load(), mask.load()
    # only the lipstick itself (dark, strongly red pixels), never the cloth behind it
    xs, ys = [p[0] for p in BULLET], [p[1] for p in BULLET]
    lum = []
    for y in range(min(ys), max(ys) + 1):
        for x in range(min(xs), max(xs) + 1):
            if mk[x, y]:
                r, g, b = px[x, y]
                if r - g < 18 or r > 215:
                    mk[x, y] = 0
                else:
                    lum.append(0.299 * r + 0.587 * g + 0.114 * b)
    mean = sum(lum) / max(len(lum), 1)
    tinted = base.copy()
    tp = tinted.load()
    for y in range(min(ys), max(ys) + 1):
        for x in range(min(xs), max(xs) + 1):
            r, g, b = px[x, y]
            k = (0.299 * r + 0.587 * g + 0.114 * b) / mean  # keep the original light and shadow
            tp[x, y] = tuple(max(0, min(255, int(c * k))) for c in rgb)
    return Image.composite(tinted, base, mask.filter(ImageFilter.GaussianBlur(0.8)))


# product name -> photo
PRODUCTS = {
    # haircare
    "Sunsilk Shampoo": "shampoo", "Tresemme Shampoo": "shampoo", "Garnier Fructis Shampoo": "shampoo",
    "Coconut Hair Oil": "hair-oil", "Elvive Argan Hair Serum": "hair-serum", "Dove Intense Repair Hair Mask": "hair-mask-open",
    # skincare
    "Beauty of Joseon Skincare": "beauty-set", "Skincare Essentials Set": "skincare-set",
    "Face Serum Set": "serum-dropper", "Garnier Vitamin C Face Serum": "serum-hydrating", "The Ordinary Niacinamide Serum": "serum-balancing",
    "Hydrogel Under Eye Patches": "eye-patches",
    "Cleansing Face Mask": "glow-face-mask", "Mud Face Mask": "mud-mask", "Peel-Off Face Mask": "clay-tube",
    "Liquid Concealer": "concealer", "Aloe Vera Herbal Gel": "aloe-gel", "CeraVe Sunblock": "sunscreen-cerave",
    "Lip Sleeping Mask": "lip-sleeping-mask", "Vaseline Lip Therapy": "lip-balm",
    # lip gloss
    "MAC Pink Lip Gloss": "gloss-pink", "MAC Glossy Brown Lip Gloss": "gloss-nude",
    "Huda Red Berry Lip Gloss": "gloss-berry", "Huda Velvet Brown Lip Gloss": "gloss-velvet",
    "Nivea Soft Moisturizing Cream": "face-cream", "Neutrogena Hydro Boost Moisturizer": "face-cream",
    "Cetaphil Gentle Skin Cleanser": "cleanser",
    # makeup: face
    "Miss Rose Beige 1 Foundation": "foundation-pump", "Miss Rose Natural Foundation": "foundation-gold",
    "Natural Foundation": "foundation-pump", "Beige 1 Foundation": "foundation-gold",
    "Kashees Foundation": "foundation-pump", "Kashees Natural Foundation": "foundation-gold",
    "MARS Foundation": "foundation-pump", "Miss Rose Matte Ivory Foundation": "foundation-gold",
    "Maybelline Fit Me Foundation": "foundation-pump", "L'Oreal Infallible Foundation": "foundation-gold",
    "BB Cream": "bb-cream", "Beige 1 BB Cream": "bb-cream", "Beige 2 BB Cream": "bb-cream", "Natural BB Cream": "bb-cream",
    "Cossy Primer": "primer", "Makeup Fixer": "setting-spray",
    "Maybelline Compact Powder": "compact-powder", "Sugar Pop Blush": "blush-pink",
    "Nude Rose Eyeshadow Palette": "eyeshadow",
    # lipsticks
    "MAC Red Lipstick": "lipstick-red", "MAC Red Matte Lipstick": "lipstick-matte-red", "MAC Maroon Lipstick": "lipstick-maroon",
    "Rosy Pink Lipstick": "lipstick-rosy-pink", "Rosy Red Lipstick": "lipstick-rosy-red",
    "Miss Rose Nude Pink Lipstick": "lipstick-nude-pink", "Miss Rose Skin Tone Lipstick": "lipstick-skin",
    "Miss Rose Brown Matte Lipstick": "lipstick-brown-matte", "Huda Brown Lipstick": "lipstick-brown",
    "Huda Brown Shade Lipstick": "lipstick-brown-shade", "Huda Pink Fly Lipstick": "lipstick-pink",
    "Huda Skin Shade Lipstick": "lipstick-nude", "Maybelline Creamy Matte Lipstick": "lipstick-berry",
    # eyes
    "ELF Waterproof Liner": "eyeliner", "NYX Epic Ink Liner": "eyeliner", "L'Oreal Liner": "eyeliner",
    "MAC Eyeliner": "eyeliner", "Matte Eyeliner": "eyeliner", "Lakme Kohl Kajal": "eyeliner",
    "High Volume Mascara": "mascara", "MAC Lash Waterproof Mascara": "mascara", "MARS Mascara": "mascara",
    "NARS Mascara": "mascara", "Maybelline Lash Sensational Mascara": "mascara",
    # perfumes
    "Dior Perfume": "perfume-black", "J. Perfumes": "perfume-frost", "Janan Intense Perfume": "perfume-plum",
    "Janan J. Perfume": "perfume-green", "Zara Perfume": "perfume-gold", "Amber Oud Perfume": "perfume-gold",
    "Rose Musk Perfume": "perfume-pink", "Vanilla Noir Perfume": "perfume-black",
}


def enhance(image, size=900):
    """Cleanest upscale possible without an AI model: denoise, resample in steps, then sharpen edges."""
    image = image.filter(ImageFilter.SMOOTH)
    while image.width * 2 < size:
        image = image.resize((image.width * 2, image.height * 2), Image.LANCZOS)
        image = image.filter(ImageFilter.UnsharpMask(radius=1.0, percent=45, threshold=2))
    image = image.resize((size, size), Image.LANCZOS)
    image = image.filter(ImageFilter.UnsharpMask(radius=2.2, percent=95, threshold=2))
    image = image.filter(ImageFilter.UnsharpMask(radius=0.8, percent=60, threshold=2))
    image = ImageEnhance.Contrast(image).enhance(1.05)
    return ImageEnhance.Color(image).enhance(1.04)


def save(image, name, size=900):
    image = image.convert("RGB")
    if image.width > size:
        image = image.resize((size, size), Image.LANCZOS)
    elif image.width < 700:
        image = enhance(image, size)
    image.save(os.path.join(OUT, name + ".jpg"), quality=92, subsampling=0, optimize=True, progressive=True)


# Corners where a neighbouring collage frame pokes into a crop: (area to cover, area mirrored over it).
PATCHES = {
    "shampoo": ((340, 0, 392, 200), (288, 0, 340, 200)),
    "hair-mask-open": ((0, 0, 52, 110), (52, 0, 104, 110)),
}


def cover_frame(image, target, donor):
    image.paste(image.crop(donor).transpose(Image.FLIP_LEFT_RIGHT), target[:2])


def build():
    os.makedirs(OUT, exist_ok=True)
    for name, (filename, box) in CROPS.items():
        crop = Image.open(os.path.join(SRC, filename)).convert("RGB").crop(box)
        if name in PATCHES:
            cover_frame(crop, *PATCHES[name])
        save(crop, name)
        if name == "lipstick":
            for shade, rgb in SHADES.items():
                save(recolour_lipstick(crop, rgb), "lipstick-" + shade)
    # the wide group shot is the home page hero
    Image.open(os.path.join(SRC, GROUP)).convert("RGB").save(os.path.join(OUT, "hero.jpg"), quality=88, optimize=True, progressive=True)
    banner = Image.open(os.path.join(SRC, P + "9a57vb9a57vb9a57.jpg")).convert("RGB")
    banner.resize((1400, round(1400 * banner.height / banner.width)), Image.LANCZOS).save(os.path.join(OUT, "banner-perfume.jpg"), quality=88, optimize=True, progressive=True)
    print("wrote", len(os.listdir(OUT)), "images to assets/photos")


def apply():
    sys.path.insert(0, ROOT)
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "diva_essence.settings")
    import django
    django.setup()
    from products.models import Product

    changed, kept = 0, []
    for product in Product.objects.order_by("category__name", "name"):
        photo = PRODUCTS.get(product.name)
        if not photo:
            kept.append(product.name)
            continue
        product.image = f"assets/photos/{photo}.jpg"
        product.save(update_fields=["image", "updated_at"])
        changed += 1
    print(f"{changed} products now use your photos; {len(kept)} have no matching photo yet:")
    print("  " + ", ".join(kept))
    update_seed()


def update_seed():
    """Keep a freshly seeded database consistent with the live one."""
    import re
    path = os.path.join(ROOT, "seed_db.py")
    lines = open(path, encoding="utf-8").read().split("\n")
    for i, line in enumerate(lines):
        found = re.match(r'^(\s*\(")([^"]+)(".*?")(assets/[^"]+)(".*)$', line)
        if found and found.group(2) in PRODUCTS:
            lines[i] = found.group(1) + found.group(2) + found.group(3) + f"assets/photos/{PRODUCTS[found.group(2)]}.jpg" + found.group(5)
    open(path, "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    build()
    if "--apply" in sys.argv:
        apply()
