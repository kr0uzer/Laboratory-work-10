from django.contrib import admin
from .models import Clients, Cars, Repairs

@admin.register(Clients)
class ClientsAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'contact_person', 'phone', 'bank_account')
    search_fields = ('company_name', 'contact_person')
    list_filter = ('company_name',)

@admin.register(Cars)
class CarsAdmin(admin.ModelAdmin):
    list_display = ('brand', 'new_price', 'client')
    list_filter = ('brand', 'client')
    search_fields = ('brand', 'client__company_name')

@admin.register(Repairs)
class RepairsAdmin(admin.ModelAdmin):
    list_display = ('start_date', 'car', 'repair_type', 'hourly_rate', 'discount_percent', 'hours_required')
    list_filter = ('repair_type', 'start_date')
    search_fields = ('car__brand', 'car__client__company_name')
    date_hierarchy = 'start_date'