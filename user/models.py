from django.db import models
import uuid
# Create your models here.

class User(models.Model):
    id = models.UUIDField(default=uuid.uuid4, primary_key=True, editable=False)
    name = models.CharField(max_length=50)
    description = models.TextField()    
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField(default=1)
    weight = models.DecimalField(decimal_places=2, max_digits=5)
    is_sellable = models.BooleanField(default=True)
    expire_at = models.DateField(null=True, blank=True) 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f'{self.name} == {self.price} == {self.quality} pc(s) left'

