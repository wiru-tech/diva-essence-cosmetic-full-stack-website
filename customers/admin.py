from django.contrib import admin
from .models import Customer

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'created_at', 'total_orders_display')
    search_fields = ('full_name', 'email', 'phone')
    ordering = ('-created_at',)

    def total_orders_display(self, obj):
        return obj.total_orders
    total_orders_display.short_description = 'Total Orders'
