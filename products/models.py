from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    machine_function = models.CharField(max_length=50)
    description = models.TextField()
    image = models.ImageField(upload_to='product_images/')
    price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name
