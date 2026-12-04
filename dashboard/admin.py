from datetime import date

from django.contrib import admin
from django.contrib.admin import AdminSite
from django.contrib.auth.admin import GroupAdmin, UserAdmin
from django.contrib.auth.models import Group, User
from django.db.models import Count, Q, Sum
from django.db.models.functions import TruncMonth
from django.utils import timezone

from coupons.admin import CouponAdmin
from coupons.models import Coupon
from customers.admin import CustomerAdmin
from customers.models import Customer
from orders.admin import OrderAdmin
from orders.models import Order, OrderItem
from products.admin import LOW_STOCK_THRESHOLD, CategoryAdmin, ProductAdmin
from products.models import Category, Product
from reviews.admin import ReviewAdmin
from reviews.models import Review

from .models import StoreSetting


def _last_12_months():
    """First day of each of the last 12 calendar months (oldest first), in local time."""
    today = timezone.localdate()
    year, month = today.year, today.month
    months = []
    for _ in range(12):
        months.append(date(year, month, 1))
        month -= 1
        if month == 0:
            month, year = 12, year - 1
    return list(reversed(months))


class DivaAdminSite(AdminSite):
    site_header = 'Diva Essence Backend Portal'
    site_title = 'Diva Essence Admin'
    index_title = 'Dashboard'

    def index(self, request, extra_context=None):
        # Every figure below is computed by the database (aggregates), never in Python loops.
        order_stats = Order.objects.aggregate(
            total_orders=Count('id'),
            pending_orders=Count('id', filter=Q(status='Pending')),
            revenue=Sum('total_price', filter=~Q(status='Cancelled')),
        )
        product_stats = Product.objects.aggregate(
            total_products=Count('id'),
            low_stock=Count('id', filter=Q(stock__lte=LOW_STOCK_THRESHOLD)),
            active_sales=Count('id', filter=Q(sale_price__isnull=False)),
        )

        months = _last_12_months()
        start = timezone.make_aware(timezone.datetime(months[0].year, months[0].month, 1))
        monthly = {
            row['month'].date().replace(day=1): row
            for row in (
                Order.objects.exclude(status='Cancelled')
                .filter(created_at__gte=start)
                .annotate(month=TruncMonth('created_at'))
                .values('month')
                .annotate(revenue=Sum('total_price'), orders=Count('id'))
                .order_by('month')
            )
        }
        chart_labels = [m.strftime('%b %Y') for m in months]
        chart_values = [float(monthly[m]['revenue']) if m in monthly else 0 for m in months]
        chart_orders = [monthly[m]['orders'] if m in monthly else 0 for m in months]

        best_sellers = (
            OrderItem.objects.exclude(order__status='Cancelled')
            .values('product_name')
            .annotate(sold=Sum('quantity'))
            .order_by('-sold', 'product_name')[:5]
        )

        extra_context = {
            **(extra_context or {}),
            'total_orders': order_stats['total_orders'],
            'pending_orders': order_stats['pending_orders'],
            'total_revenue': order_stats['revenue'] or 0,
            'total_products': product_stats['total_products'],
            'low_stock_count': product_stats['low_stock'],
            'active_sales_count': product_stats['active_sales'],
            'total_customers': Customer.objects.count(),
            'low_stock_threshold': LOW_STOCK_THRESHOLD,
            'chart_data': {'labels': chart_labels, 'revenue': chart_values, 'orders': chart_orders},
            'has_chart_data': any(chart_values),
            'recent_orders': Order.objects.prefetch_related('items')[:8],
            'sale_products': Product.objects.filter(sale_price__isnull=False).select_related('category').order_by('-updated_at')[:6],
            'low_stock_products': Product.objects.filter(stock__lte=LOW_STOCK_THRESHOLD).select_related('category').order_by('stock', 'name')[:6],
            'best_sellers': best_sellers,
        }
        return super().index(request, extra_context)


admin_site = DivaAdminSite(name='diva_admin')


class StoreSettingAdmin(admin.ModelAdmin):
    list_display = ('store_name', 'email', 'phone')

    def has_add_permission(self, request):
        return not StoreSetting.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


admin_site.register(Product, ProductAdmin)
admin_site.register(Category, CategoryAdmin)
admin_site.register(Order, OrderAdmin)
admin_site.register(Customer, CustomerAdmin)
admin_site.register(Review, ReviewAdmin)
admin_site.register(Coupon, CouponAdmin)
admin_site.register(StoreSetting, StoreSettingAdmin)
admin_site.register(User, UserAdmin)
admin_site.register(Group, GroupAdmin)
