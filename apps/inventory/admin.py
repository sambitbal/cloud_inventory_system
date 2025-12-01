from django.contrib import admin
from .models import Cloud, Tenant

@admin.register(Cloud)
class CloudAdmin(admin.ModelAdmin):
    list_display = ('name', 'provider', 'region', 'total_cpu', 'total_ram', 'total_storage', 'hourly_rate', 'is_active')
    list_filter = ('provider', 'region', 'is_active')
    search_fields = ('name', 'provider')

@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    list_display = ('name', 'cloud', 'allocated_cpu', 'allocated_ram', 'allocated_storage', 'assigned_user', 'is_available')
    list_filter = ('cloud', 'is_available')
    search_fields = ('name',)