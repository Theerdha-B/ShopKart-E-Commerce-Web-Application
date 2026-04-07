from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    name=models.CharField(max_length=200)
    details=models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    category=models.CharField(max_length=100)

    
    def __str__(self):
        return self.name
    
class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        related_name='images',
        on_delete=models.CASCADE
    )
    image = models.ImageField(upload_to='product_images/')
    def __str__(self):
        return f"Image of {self.product.name}"

class Order(models.Model):
    user_id= models.ForeignKey(User, on_delete=models.CASCADE)
    order_id = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    status=models.CharField(max_length=100)

    def __str__(self):
        return self.order_id
# Create your models here.
