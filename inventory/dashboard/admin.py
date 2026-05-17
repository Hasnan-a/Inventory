from django.contrib import admin
from .models import Product,Order,Profile
from django.contrib.auth.models import Group



class ProductForm(admin.ModelAdmin):
    list_display=('name','category','quantity')
    list_filter = ['category']
    
    
# Register your models here.


admin.site.site_header = 'Hasnan Dashboard'
admin.site.register(Product,ProductForm)
admin.site.register(Order)
admin.site.register(Profile)
# admin.site.unregister()