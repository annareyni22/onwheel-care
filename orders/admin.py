from django.contrib import admin

from .models import Vehicles,Cart,Order,Schedule,DeliveryAddress,orderd_product





# Register your models here.
admin.site.register(Vehicles)
admin.site.register(Cart)
admin.site.register(Order)
admin.site.register(Schedule)
admin.site.register(DeliveryAddress)
admin.site.register(orderd_product)



