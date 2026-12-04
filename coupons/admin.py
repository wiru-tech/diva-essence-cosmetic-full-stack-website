from django.contrib import admin
from django.utils import timezone


class ExpiryFilter(admin.SimpleListFilter):
    title = 'expiry'
    parameter_name = 'expiry'

    def lookups(self, request, model_admin):
        return [('valid', 'Not expired'), ('expired', 'Expired')]

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'valid':
            return queryset.filter(expiry_date__gte=today)
        if self.value() == 'expired':
            return queryset.filter(expiry_date__lt=today)
        return queryset


class CouponAdmin(admin.ModelAdmin):
    list_display = ('code', 'discount_percentage', 'expiry_date', 'is_expired', 'active')
    list_display_links = ('code',)
    list_editable = ('active',)
    list_filter = ('active', ExpiryFilter)
    search_fields = ('code',)
    ordering = ('-expiry_date',)

    @admin.display(boolean=True, description='Expired')
    def is_expired(self, obj):
        return obj.expiry_date < timezone.localdate()
