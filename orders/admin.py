import re

from django.contrib import admin, messages
from django.utils.html import format_html

from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    can_delete = False
    fields = ('product_name', 'quantity', 'price')
    readonly_fields = ('product_name', 'quantity', 'price')

    def has_add_permission(self, request, obj=None):
        return False


class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'customer_name', 'phone', 'payment_method', 'total_price', 'status_badge', 'status', 'created_at')
    list_display_links = ('order_number', 'customer_name')
    list_editable = ('status',)
    list_filter = ('status', 'payment_method', 'created_at')
    search_fields = ('customer_name', 'phone', 'address')
    ordering = ('-created_at', '-id')
    date_hierarchy = 'created_at'
    list_per_page = 30
    inlines = [OrderItemInline]
    actions = ['mark_processing', 'mark_shipped', 'mark_delivered', 'mark_cancelled']
    readonly_fields = ('total_price', 'coupon_code', 'discount_amount', 'created_at', 'stock_state')
    fieldsets = (
        ('Customer', {'fields': ('customer', 'customer_name', 'phone', 'address')}),
        ('Order', {'fields': ('status', 'payment_method', 'total_price', 'coupon_code', 'discount_amount', 'stock_state', 'created_at')}),
    )

    @admin.display(description='Order', ordering='id')
    def order_number(self, obj):
        return f'#DE-{obj.id}'

    @admin.display(description='Status', ordering='status')
    def status_badge(self, obj):
        return format_html('<span class="diva-badge diva-status-{}">{}</span>', obj.status.lower(), obj.status)

    @admin.display(description='Stock')
    def stock_state(self, obj):
        if not obj.pk:
            return '—'
        return 'Returned to inventory (order cancelled)' if obj.stock_restored else 'Reserved for this order'

    def get_search_results(self, request, queryset, search_term):
        # Let staff search by order number: "42", "#42" or "#DE-42".
        queryset, use_distinct = super().get_search_results(request, queryset, search_term)
        match = re.fullmatch(r'#?(?:DE-)?(\d+)', search_term.strip(), re.I)
        if match:
            queryset = queryset | self.model.objects.filter(pk=int(match.group(1)))
        return queryset, use_distinct

    def _set_status(self, request, queryset, status):
        count = 0
        # Per-object save() on purpose: it is what restores stock when an order is cancelled.
        for order in queryset:
            if order.status != status:
                order.status = status
                order.save()
                count += 1
        self.message_user(request, f'{count} order(s) marked as {status}.', messages.SUCCESS)

    @admin.action(description='Mark as Processing')
    def mark_processing(self, request, queryset):
        self._set_status(request, queryset, 'Processing')

    @admin.action(description='Mark as Shipped')
    def mark_shipped(self, request, queryset):
        self._set_status(request, queryset, 'Shipped')

    @admin.action(description='Mark as Delivered')
    def mark_delivered(self, request, queryset):
        self._set_status(request, queryset, 'Delivered')

    @admin.action(description='Mark as Cancelled (returns stock)')
    def mark_cancelled(self, request, queryset):
        self._set_status(request, queryset, 'Cancelled')
