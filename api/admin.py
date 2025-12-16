from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Item  # импорт модели

admin.site.register(Item)
