from django.contrib import admin
from django.contrib.admin import AdminSite
from django.db.models import Sum
from django.db.models.functions import TruncMonth
import json

from products.models import Product, Category
from orders.models import Order
from customers.models import Customer
from reviews.models import Review
from coupons.models import Coupon
from .models import StoreSetting

from products.admin import ProductAdmin, CategoryAdmin
from customers.admin import CustomerAdmin
from orders.admin import OrderAdmin
from reviews.admin import ReviewAdmin
from coupons.admin import CouponAdmin

class DivaAdminSite(AdminSite):
    site_header = "Diva Essence Backend Portal"
    site_title = "Diva Essence Admin Studio"
    index_title = "Dashboard, Analytics & Catalog Control"

    def index(self, request, extra_context=None):
        extra_context = extra_context or {}
        
        # Aggregate reports
        total_rev = Order.objects.aggregate(total=Sum('total_price'))['total'] or 0
        extra_context['total_revenue'] = total_rev
        extra_context['total_orders'] = Order.objects.count()
        extra_context['total_customers'] = Customer.objects.count()
        extra_context['total_products'] = Product.objects.count()
        
        # Monthly Revenue Chart (group by month)
        monthly_data = (
            Order.objects.annotate(month=TruncMonth('created_at'))
            .values('month')
            .annotate(revenue=Sum('total_price'))
            .order_by('month')[:12]
        )
        
        labels = []
        values = []
        for item in monthly_data:
            if item['month']:
                labels.append(item['month'].strftime('%b %Y'))
                values.append(float(item['revenue']))
                
        # If no orders exist yet, load demo growth data to chart
        if not labels:
            labels = ["Jan 2026", "Feb 2026", "Mar 2026", "Apr 2026", "May 2026", "Jun 2026", "Jul 2026"]
            values = [12450, 21200, 29950, 38700, 54300, 71200, 83650]
            
        extra_context['monthly_labels'] = json.dumps(labels)
        extra_context['monthly_values'] = json.dumps(values)
        
        return super().index(request, extra_context)

admin_site = DivaAdminSite(name='diva_admin')

# Register models in the custom admin site
admin_site.register(Product, ProductAdmin)
admin_site.register(Category, CategoryAdmin)
admin_site.register(Order, OrderAdmin)
admin_site.register(Customer, CustomerAdmin)
admin_site.register(Review, ReviewAdmin)
admin_site.register(Coupon, CouponAdmin)

@admin.register(StoreSetting, site=admin_site)
class StoreSettingAdmin(admin.ModelAdmin):
    list_display = ('store_name', 'email', 'phone')
    
    def has_add_permission(self, request):
        return not StoreSetting.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
