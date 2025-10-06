from django.db import models

# Create your models here.

# The master table.
class Vendor(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)

    # To parse the data in string form instead of an object.
    def __str__(self):
        return self.name
    
# Fruits table.
class Fruits(models.Model):
    name = models.CharField(max_length=100, unique=True)
    color = models.CharField(max_length=50)
    price_per_kg = models.DecimalField(max_digits=6, decimal_places=2)

    # One to Many field for Vendor(master) table.
    # Enabled CASCADE delete to delete data from each referenced place.
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='fruits')

    def __str__(self):
        return self.name
    
# Cycle table. 
class Cycle(models.Model):
    name = models.CharField(max_length=100)
    model = models.CharField(max_length=100, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # One to Many field for Vendor(master) table.
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='cycle')

    def __str__(self):
        return self.name
