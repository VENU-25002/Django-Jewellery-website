from django.contrib import admin
from .models import Jewellery

# Register your models here.
@admin.register(Jewellery)
class JewelleryAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price')
    search_fields = ('name', 'category')
    list_filter = ('category',)
