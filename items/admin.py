from django.contrib import admin

# Register your models here.
from .models import  Category,Item


# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#       list_display = ['name']

admin.site.register(Category)


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display=['name']
