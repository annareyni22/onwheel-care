from django.db import models
from customers.models import Customer
from services.models import Services
from django.contrib.auth.models import User
from django.conf import settings
from datetime import time 
from django.core.validators import EmailValidator


class Vehicles(models.Model):
    model_name = models.CharField(max_length=10,unique=True)  # The name of the vehicle model
    model_price = models.DecimalField(max_digits=10, decimal_places=2, default=1)  # The price of the vehicle, with 2 decimal places

    def __str__(self):
        return self.model_name  # Display the model name when the object is represented as a string



class Cart(models.Model):
    username = models.CharField(max_length=20)
    service_id = models.ForeignKey(Services, on_delete=models.CASCADE)
    model_name = models.ForeignKey(Vehicles, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"Cart of {self.username} with vehicle {self.model_name.model_name} and service {self.service_id.id}"




class Schedule(models.Model):
    name= models.CharField(max_length=255)  # Name of the schedule
    start_time = models.TimeField()  # Default start time is 9:00 AM
    end_time = models.TimeField()  # Default end time is 5:00 PM
    update_time = models.DateTimeField(auto_now=True)  # Automatically set to now when the object is created or updated

    def __str__(self):
        return f"Schedule {self.id} - Order {self.name} - {self.end_time} {self.update_time}"


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE) 
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('approved', 'Approved'),
        ('Cancelled', 'Cancelled'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    date = models.DateTimeField(blank=True,null=True)  # Date when the order was created
    scheduled_time = models.ForeignKey(Schedule, on_delete=models.CASCADE, null=True, blank=True)
    def __str__(self):
        return f"Order #{self.id} - {self.user.username} - {self.status} - ${self.total_price}"

    
class orderd_product(models.Model):
    order_id = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_products')
    vehicle_type = models.CharField(max_length=255)
    service = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    item=models.ForeignKey(Services, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"orderd_product {self.order.id} - Vehicle {self.vehicle.model_name} - Service {self.service.name}"


class DeliveryAddress(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=10)
    email = models.EmailField(max_length=255, default='example@example.com', validators=[EmailValidator()], blank=False, null=False)
    address = models.TextField()
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=25, blank=True)
    zip_code = models.CharField(max_length=7)

    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    order_id = models.PositiveIntegerField(null=True, blank=True, default=0)

    def __str__(self):
        return f"{self.name} - {self.address}, {self.city}"

class Feedback(models.Model):
    RATING_CHOICES = [
        ('Excellent', 'Excellent'),
        ('Good', 'Good'),
        ('Average', 'Average'),
        ('Poor', 'Poor'),
    ]
    
    username = models.CharField(max_length=150, default="Anonymous")
    description = models.TextField()
    rating = models.CharField(max_length=10, choices=RATING_CHOICES)

    def __str__(self):
        return f"{self.user.username} - {self.rating}"