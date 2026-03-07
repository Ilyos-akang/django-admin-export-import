# app_name/resources.py
from import_export import resources
from .models import Phone

class PhoneResource(resources.ModelResource):
    class Meta:
        model = Phone
        # Define the fields to include/exclude/order
        fields = ('id', 'title', 'info', 'price',"brand", "memory", "ram", "is_active") 
        # Skip importing unchanged records
        skip_unchanged = True
