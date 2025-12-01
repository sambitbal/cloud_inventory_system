from django.contrib import admin
from .models import CloudCost, TenantCost, Invoice

@admin.register(CloudCost)
class CloudCostAdmin(admin.ModelAdmin):
    list_display = ('cloud', 'month', 'total_hours', 'total_cost')
    list_filter = ('month', 'cloud')

@admin.register(TenantCost)
class TenantCostAdmin(admin.ModelAdmin):
    list_display = ('tenant', 'month', 'total_hours', 'total_cost')
    list_filter = ('month', 'tenant__cloud')

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('user', 'booking', 'amount', 'paid', 'created_at')
    list_filter = ('paid', 'created_at')