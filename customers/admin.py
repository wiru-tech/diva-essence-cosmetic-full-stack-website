from django.contrib import admin
from django.db.models import Count
from django.urls import reverse
from django.utils.html import format_html

from orders.models import Order


class CustomerOrderInline(admin.TabularInline):
    model = Order
    extra = 0
    can_delete = False
    fields = ('order_link', 'status', 'total_price', 'payment_method', 'created_at')
    readonly_fields = fields

    def has_add_permission(self, request, obj=None):
        return False

    @admin.display(description='Order')
    def order_link(self, obj):
        url = reverse('admin:orders_order_change', args=[obj.pk])
        return format_html('<a href="{}">#DE-{}</a>', url, obj.pk)


class CustomerAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'created_at', 'total_orders_display')
    search_fields = ('full_name', 'email', 'phone')
    ordering = ('-created_at',)
    inlines = [CustomerOrderInline]

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_orders=Count('orders'))

    @admin.display(description='Total orders', ordering='_orders')
    def total_orders_display(self, obj):
        return obj._orders
