from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'sale_price', 'stock', 'rating', 'image_thumbnail')
    list_filter = ('category', 'badge', 'created_at')
    search_fields = ('name', 'description', 'brand')
    ordering = ('-created_at',)

    def image_thumbnail(self, obj):
        if obj.image:
            # Safe mapping for both media URLs and raw static mock asset paths
            url = str(obj.image)
            if url.startswith('http') or url.startswith('/') or url.startswith('/media/'):
                pass
            elif 'assets/' in url:
                url = f'/assets/{url.split("assets/")[-1]}'
            elif obj.image and hasattr(obj.image, 'url'):
                url = obj.image.url
            else:
                url = f'/media/{url}'
            return format_html('<img src="{}" style="width: 45px; height: 45px; object-fit: cover; border-radius: 4px;" />', url)
        return "-"
    image_thumbnail.short_description = 'Thumbnail'
