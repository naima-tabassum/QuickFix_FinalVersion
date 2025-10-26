

# Create your models here.

from django.db import models

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

class Provider(models.Model):
    name = models.CharField(max_length=100)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)


    
    rating = models.FloatField(default=0.0)
    availability = models.BooleanField(default=True)

    def __str__(self):
        return self.name


