from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name_plural = "categories"  # fixes "categorys" in admin panel

    def __str__(self):
        return self.name   # like Laravel's toString — shows name in admin