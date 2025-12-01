from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Cloud, Tenant
from .forms import CloudForm, TenantForm

def is_admin(user):
    return user.is_authenticated and user.is_admin

@login_required
def dashboard(request):
    clouds = Cloud.objects.filter(is_active=True)
    tenants = Tenant.objects.all()
    return render(request, 'inventory/dashboard.html', {
        'clouds': clouds,
        'tenants': tenants
    })

@user_passes_test(is_admin)
def cloud_list(request):
    clouds = Cloud.objects.all()
    return render(request, 'inventory/cloud_list.html', {'clouds': clouds})

@user_passes_test(is_admin)
def cloud_create(request):
    if request.method == 'POST':
        form = CloudForm(request.POST)
        if form.is_valid():
            cloud = form.save(commit=False)
            cloud.created_by = request.user
            cloud.save()
            messages.success(request, 'Cloud created successfully!')
            return redirect('inventory:cloud_list')
    else:
        form = CloudForm()
    return render(request, 'inventory/cloud_form.html', {'form': form, 'title': 'Create Cloud'})

@user_passes_test(is_admin)
def tenant_create(request):
    if request.method == 'POST':
        form = TenantForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tenant created successfully!')
            return redirect('inventory:dashboard')
    else:
        form = TenantForm()
    return render(request, 'inventory/tenant_form.html', {'form': form, 'title': 'Create Tenant'})