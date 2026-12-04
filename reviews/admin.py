from django.contrib import admin


class ReviewAdmin(admin.ModelAdmin):
    list_display = ('stars', 'customer_name', 'product_label', 'rating', 'comment_preview', 'created_at')
    list_display_links = ('stars', 'customer_name')
    list_filter = ('rating', 'created_at')
    list_select_related = ('product',)
    search_fields = ('customer_name', 'product_name', 'product__name', 'comment')
    ordering = ('-created_at',)

    @admin.display(description='Rating', ordering='rating')
    def stars(self, obj):
        return obj.stars_str

    @admin.display(description='Product')
    def product_label(self, obj):
        return obj.product.name if obj.product_id else (obj.product_name or '—')

    @admin.display(description='Comment')
    def comment_preview(self, obj):
        return obj.comment if len(obj.comment) <= 70 else obj.comment[:67] + '…'
