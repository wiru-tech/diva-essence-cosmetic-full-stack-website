from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView
from django.conf import settings
from django.conf.urls.static import static
import os
from dashboard import views as dash_views
from dashboard.admin import admin_site

urlpatterns = [
    path('admin/', admin_site.urls),
    path('', dash_views.index_view, name='index'),
    # The old custom dashboard is gone: /admin/ is the only backend. Keep old bookmarks working.
    path('admin-dashboard/', RedirectView.as_view(url='/admin/', permanent=True)),
    path('api/login-register/', dash_views.login_register_api, name='login_register_api'),
    path('api/logout/', dash_views.logout_api, name='logout_api'),
    path('api/orders/create/', dash_views.create_order_api, name='create_order_api'),
    path('api/sync-catalog/', dash_views.sync_catalog_api, name='sync_catalog_api'),
    path('api/admin-orders/', dash_views.admin_orders_api, name='admin_orders_api'),
    path('api/my-orders/', dash_views.my_orders_api, name='my_orders_api'),
    path('api/update-order-status/', dash_views.update_order_status_api, name='update_order_status_api'),
    path('api/validate-coupon/', dash_views.validate_coupon_api, name='validate_coupon_api'),
]

# Serve media files
if settings.MEDIA_URL and settings.MEDIA_ROOT:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Serve static assets at /assets/ directly to support hardcoded image and video paths in frontend files
assets_dir = os.path.join(settings.BASE_DIR, 'assets')
if os.path.exists(assets_dir):
    urlpatterns += static('/assets/', document_root=assets_dir)
