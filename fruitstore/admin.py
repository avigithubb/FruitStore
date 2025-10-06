from django.contrib import admin
from .models import Vendor, Fruits, Cycle

# Register your models here.

# Created saparate class for inline view in Vendor table.
class FruitInline(admin.TabularInline):
    model = Fruits

    # Added this field to show one extra blank form.
    extra = 1

class CycleInline(admin.TabularInline):
    model = Cycle
    extra = 1

class VendorAdmin(admin.ModelAdmin):
    # To display fields in list view could also be stacked.
    inlines = [FruitInline, CycleInline]

# Registered Vendor as admin or master table.
admin.site.register(Vendor, VendorAdmin)

# Registered tables individually to access them saparatly as well.
admin.site.register(Fruits)
admin.site.register(Cycle)
