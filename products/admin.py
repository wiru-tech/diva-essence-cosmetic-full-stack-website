from decimal import Decimal, ROUND_HALF_UP

from django.contrib import admin, messages
from django.db.models import Count
from django.templatetags.static import static
from django.utils.html import format_html

from .models import Category, Product

LOW_STOCK_THRESHOLD = 12


def product_image_url(image):
    """Works for uploaded media files and for bundled images under assets/."""
    if not image:
        return ''
    name = image.name
    if name.startswith(('http://', 'https://', '/')):
        return name
    if 'assets/' in name:
        return static(name)
    return image.url


class SaleFilter(admin.SimpleListFilter):
    title = 'sale price'
    parameter_name = 'on_sale'

    def lookups(self, request, model_admin):
        return [('yes', 'On sale'), ('no', 'Not on sale')]

    def queryset(self, request, queryset):
        if self.value() == 'yes':
            return queryset.filter(sale_price__isnull=False)
        if self.value() == 'no':
            return queryset.filter(sale_price__isnull=True)
        return queryset


class LowStockFilter(admin.SimpleListFilter):
    title = 'stock level'
    parameter_name = 'stock_level'

    def lookups(self, request, model_admin):
        return [('out', 'Out of stock'), ('low', f'Low (up to {LOW_STOCK_THRESHOLD})'), ('ok', 'In stock')]

    def queryset(self, request, queryset):
        if self.value() == 'out':
            return queryset.filter(stock__lte=0)
        if self.value() == 'low':
            return queryset.filter(stock__lte=LOW_STOCK_THRESHOLD)
        if self.value() == 'ok':
            return queryset.filter(stock__gt=LOW_STOCK_THRESHOLD)
        return queryset


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('image_thumbnail', 'name', 'description', 'product_count')
    list_display_links = ('image_thumbnail', 'name')
    search_fields = ('name',)

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_product_count=Count('products'))

    @admin.display(description='Image')
    def image_thumbnail(self, obj):
        url = product_image_url(obj.image)
        return format_html('<img class="diva-thumb" src="{}" alt="" />', url) if url else '—'

    @admin.display(description='Products', ordering='_product_count')
    def product_count(self, obj):
        return obj._product_count


class ProductAdmin(admin.ModelAdmin):
    list_display = ('image_thumbnail', 'name', 'category', 'price', 'sale_price', 'stock', 'badge', 'rating')
    list_display_links = ('image_thumbnail', 'name')
    list_editable = ('price', 'sale_price', 'stock')
    list_filter = ('category', 'badge', SaleFilter, LowStockFilter)
    list_select_related = ('category',)
    search_fields = ('name', 'description', 'brand')
    ordering = ('-created_at',)
    list_per_page = 30
    readonly_fields = ('image_preview', 'created_at', 'updated_at')
    actions = ['mark_on_sale', 'remove_sale_price']
    fieldsets = (
        (None, {'fields': ('name', 'category', 'brand', 'description')}),
        ('Image', {'fields': ('image', 'image_preview')}),
        ('Pricing & stock', {'fields': ('price', 'sale_price', 'stock', 'badge', 'rating')}),
        ('Dates', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )

    def lookup_allowed(self, lookup, value, request=None):
        # Lets the dashboard cards link to e.g. ?stock__lte=12 and ?sale_price__isnull=False
        if lookup in ('stock__lte', 'stock__gte', 'sale_price__isnull'):
            return True
        return super().lookup_allowed(lookup, value, request)

    @admin.display(description='Image')
    def image_thumbnail(self, obj):
        url = product_image_url(obj.image)
        return format_html('<img class="diva-thumb" src="{}" alt="" />', url) if url else '—'

    @admin.display(description='Current image')
    def image_preview(self, obj):
        url = product_image_url(obj.image) if obj and obj.pk else ''
        return format_html('<img class="diva-preview" src="{}" alt="" />', url) if url else 'No image yet.'

    @admin.action(description='Mark on sale (-10%%)')
    def mark_on_sale(self, request, queryset):
        count = 0
        for product in queryset:
            product.sale_price = (product.price * Decimal('0.9')).quantize(Decimal('1'), rounding=ROUND_HALF_UP)
            product.badge = 'Sale'
            product.save(update_fields=['sale_price', 'badge', 'updated_at'])
            count += 1
        self.message_user(request, f'{count} product(s) are now 10% off.', messages.SUCCESS)

    @admin.action(description='Remove sale price')
    def remove_sale_price(self, request, queryset):
        count = 0
        for product in queryset.filter(sale_price__isnull=False):
            product.sale_price = None
            if product.badge == 'Sale':
                product.badge = ''
            product.save(update_fields=['sale_price', 'badge', 'updated_at'])
            count += 1
        self.message_user(request, f'Sale price removed from {count} product(s).', messages.SUCCESS)
