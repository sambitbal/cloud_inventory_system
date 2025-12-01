from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Sum
from datetime import datetime, timedelta
from .models import CloudCost, TenantCost, Invoice
from apps.inventory.models import Cloud, Tenant
from apps.booking.models import Booking

def is_admin(user):
    return user.is_authenticated and user.is_admin

@user_passes_test(is_admin)
def cloud_costs(request):
    clouds = Cloud.objects.all()
    cloud_data = []
    
    for cloud in clouds:
        total_bookings = Booking.objects.filter(tenant__cloud=cloud, status='completed')
        total_hours = sum([booking.duration_hours for booking in total_bookings])
        total_cost = cloud.hourly_rate * total_hours
        
        cloud_data.append({
            'cloud': cloud,
            'total_hours': total_hours,
            'total_cost': total_cost,
            'tenants_count': cloud.tenants.count()
        })
    
    return render(request, 'billing/cloud_costs.html', {'cloud_data': cloud_data})

@user_passes_test(is_admin)
def tenant_costs(request):
    tenants = Tenant.objects.all()
    tenant_data = []
    
    for tenant in tenants:
        bookings = Booking.objects.filter(tenant=tenant, status='completed')
        total_hours = sum([booking.duration_hours for booking in bookings])
        total_cost = tenant.hourly_cost * total_hours
        
        tenant_data.append({
            'tenant': tenant,
            'total_hours': total_hours,
            'total_cost': total_cost,
            'bookings_count': bookings.count()
        })
    
    return render(request, 'billing/tenant_costs.html', {'tenant_data': tenant_data})

@login_required
def my_invoices(request):
    invoices = Invoice.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'billing/my_invoices.html', {'invoices': invoices})