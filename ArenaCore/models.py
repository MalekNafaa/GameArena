import uuid

from django.db import models

# Create your models here.

class Category(models.Model):
    Status = (
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    )
    UUID = models.UUIDField(default=uuid.uuid4, editable=False)
    category_status = models.CharField(max_length=10, choices=Status, default='Inactive')
    name = models.CharField(max_length=50)
    total = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name

class Product(models.Model):
    In_stock = (
        ('In Stock', 'In Stock'),
        ('Out of Stock', 'Out of Stock'),
    )
    UUID = models.UUIDField(default=uuid.uuid4, editable=False)
    category = models.ForeignKey(Category, on_delete=models.DO_NOTHING)
    product_status = models.CharField(max_length=25, choices=In_stock, default='Inactive')
    name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    total = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name

class Order(models.Model):
    Order_status = (
        ('Pending', 'Pending'),
        ('Delivered', 'Delivered'),
    )
    UUID = models.UUIDField(default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=50)
    total = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name

class OrderItem(models.Model):
    UUID = models.UUIDField(default=uuid.uuid4, editable=False)
    order = models.ForeignKey(Order, on_delete=models.DO_NOTHING)
    product = models.ForeignKey(Product, on_delete=models.DO_NOTHING)
    quantity = models.IntegerField(default=0)
    total = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.order.total} - {self.order.id}"
