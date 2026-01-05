from django.db import models
from django.core.exceptions import ValidationError


# Create your models here.
def file_size_validator(value):
    limit=6000
    if value.size>limit:
        raise ValidationError('file too large.size should not exceed 6 mib.')

class Product(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='images/',validators=[file_size_validator])
    description = models.CharField(max_length=400,null=True)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    
    def __str__(self):
        return self.name
    


    