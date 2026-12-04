from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from products.models import Product

class Review(models.Model):
    customer_name = models.CharField(max_length=200)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    product_name = models.CharField(max_length=200, blank=True)
    rating = models.IntegerField(default=5, validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def stars_str(self):
        # Return star characters representing the rating (e.g. ★★★★★)
        rating_val = max(1, min(self.rating, 5))
        return '★' * rating_val + '☆' * (5 - rating_val)

    def __str__(self):
        return f"{self.customer_name} - {self.rating} Stars"
