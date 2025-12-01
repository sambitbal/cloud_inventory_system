from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'tenant', 'start_date', 'end_date', 'status', 'total_cost')
    list_filter = ('status', 'start_date', 'tenant__cloud')
    search_fields = ('user__username', 'tenant__name')
    readonly_fields = ('total_cost', 'duration_hours')