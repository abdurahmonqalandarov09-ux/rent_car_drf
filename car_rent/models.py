from django.db import models
from django.contrib.auth.models import User, AbstractUser




class CustomUser(AbstractUser):
    phone = models.CharField(max_length=13)
    birth_date = models.DateField(null=True, blank=True)



class Profile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='profile')
    address = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.user.username





class Car(models.Model):
    TRANSMISSION = [
        ('manual', 'manual'),
        ('automatic', 'automatic')
    ]
    FUELS = [
        ('petrol', 'petrol'),
        ('diesel', 'diesel'),
        ('hybrid', 'hybrid'),
        ('electric', 'electric')
    ]
    model = models.CharField(max_length=120)
    brand = models.CharField(max_length=120)
    year = models.PositiveIntegerField()
    color = models.CharField(max_length=120)
    description = models.TextField()
    transmission = models.CharField(max_length=120, choices=TRANSMISSION)
    fuels = models.CharField(max_length=120, choices=FUELS)
    seats = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    is_available = models.BooleanField(default=True)


    def __str__(self):
        return f'{self.model} {self.brand}'




class Rental(models.Model):
    STATUS = [
        ('active', 'active'),
        ('finished', 'finished'),
        ('cancelled', 'cancelled')
    ]
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='rental')
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='rental')
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=120, choices=STATUS)
    total_price = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)










    

    