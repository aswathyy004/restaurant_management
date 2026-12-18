from django import forms
from . import models

class FoodForm(forms.Form):
    class Meta:
        fields = [
            'name',
            'category',
            'description',
            'price',
            'food_type',
            'availability',
        ]
        
        