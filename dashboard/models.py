from django.db import models

class StoreSetting(models.Model):
    store_name = models.CharField(max_length=100, default="Diva Essence")
    logo = models.ImageField(upload_to='settings/', null=True, blank=True)
    email = models.EmailField(default="hello@divaessence.example")
    phone = models.CharField(max_length=50, blank=True)
    address = models.TextField(blank=True)
    admin_name = models.CharField(max_length=100, default="Admin")
    admin_email = models.EmailField(default="admin@divaessence.com")
    admin_profile_picture = models.ImageField(upload_to='settings/', null=True, blank=True)

    class Meta:
        verbose_name = "Store Setting"
        verbose_name_plural = "Store Settings"

    def __str__(self):
        return self.store_name

    @classmethod
    def get_settings(cls):
        settings, created = cls.objects.get_or_create(id=1)
        return settings
