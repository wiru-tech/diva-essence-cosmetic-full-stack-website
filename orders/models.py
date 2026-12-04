from django.db import models, transaction
from django.db.models import F

from customers.models import Customer
from products.models import Product


class Order(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Processing', 'Processing'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    customer_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=50)
    address = models.TextField()
    payment_method = models.CharField(max_length=50, default="COD")
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default="Pending")
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    coupon_code = models.CharField(max_length=50, blank=True)
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    # True while this order's stock has been handed back to the shop (i.e. the order is Cancelled).
    stock_restored = models.BooleanField(default=False, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at', '-id']

    @property
    def display_id(self):
        return f"#DE-{self.id}"

    def __str__(self):
        return f"Order #{self.id} - {self.customer_name}"

    def save(self, *args, **kwargs):
        """Keep stock consistent when an order is cancelled (once) or un-cancelled.

        Every code path that changes `status` (admin list_editable, bulk actions, the change form)
        goes through save(), so the stock adjustment cannot be skipped or applied twice.
        """
        with transaction.atomic():
            super().save(*args, **kwargs)
            if self.pk is None:
                return
            if self.status == 'Cancelled' and not self.stock_restored:
                self._adjust_stock(+1)
                Order.objects.filter(pk=self.pk).update(stock_restored=True)
                self.stock_restored = True
            elif self.status != 'Cancelled' and self.stock_restored:
                self._adjust_stock(-1)
                Order.objects.filter(pk=self.pk).update(stock_restored=False)
                self.stock_restored = False

    def _adjust_stock(self, direction):
        for item in self.items.select_related('product'):
            if not item.product_id:
                continue
            if direction > 0:
                Product.objects.filter(pk=item.product_id).update(stock=F('stock') + item.quantity)
            else:
                # Re-opening a cancelled order takes the units out again (never below zero).
                product = Product.objects.select_for_update().get(pk=item.product_id)
                product.stock = max(product.stock - item.quantity, 0)
                product.save(update_fields=['stock'])


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    product_name = models.CharField(max_length=200)
    quantity = models.IntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.product_name}"
