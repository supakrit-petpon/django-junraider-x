from django.contrib import admin
from .models import Subcription

# Register your models here.
class SubcriptionAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'status', 'registered_at']
    search_fields = ['name', 'email']
    list_filter = ['status']

admin.site.register(Subcription, SubcriptionAdmin)