from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.
class Food(models.Model):

    CATEGORY_CHOICES = [
        ('Starter','Starter'),
        ('Main Course','Main Course'),
        ('Dessert','Dessert'),
        ('Beverages','Beverages'),
    ]

    FOOD_TYPE_CHOICES = [
        ('Veg','Veg'),
        ('Non-Veg','Non-Veg'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100,choices=CATEGORY_CHOICES)
    description = models.TextField()
    price = models.DecimalField()
    food_type = models.CharField(choices=FOOD_TYPE_CHOICES)
    availability = models.BooleanField(default=True)

    def clean(self):
        if self.price is not None and self.price <= 0:
            ValidationError(
                {'price':'Price must be greater than zero.'}
            )

    def __str__(self):
        return self.name()        
