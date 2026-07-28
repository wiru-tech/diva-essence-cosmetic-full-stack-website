from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='categories/', null=True, blank=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    brand = models.CharField(max_length=100, default="Diva Essence")
    image = models.ImageField(upload_to='products/', null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    sale_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    stock = models.IntegerField(default=18)
    badge = models.CharField(max_length=50, blank=True)
    rating = models.FloatField(default=4.8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def slug(self):
        return slugify(self.name) or "product"

    @property
    def section(self):
        # Infer section from category name
        cat_name = self.category.name.lower()
        if 'hair' in cat_name:
            return 'haircare'
        elif 'skin' in cat_name:
            return 'skincare'
        elif 'perfume' in cat_name:
            return 'perfumes'
        return 'makeup'

    def __str__(self):
        return self.name
