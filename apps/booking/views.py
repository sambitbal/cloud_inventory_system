from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Booking
from .forms import BookingForm
from apps.inventory.models import Tenant

def is_admin(user):
    return user.is_authenticated and user.is_admin

@login_required
def available_tenants(request):
    tenants = Tenant.objects.filter(is_available=True)
    return render(request, 'booking/available_tenants.html', {'tenants': tenants})

@login_required
def create_booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()
            messages.success(request, 'Booking request submitted successfully!')
            return redirect('booking:my_bookings')
    else:
        form = BookingForm()
    return render(request, 'booking/create_booking.html', {'form': form})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'booking/my_bookings.html', {'bookings': bookings})

@user_passes_test(is_admin)
def manage_bookings(request):
    bookings = Booking.objects.all().order_by('-created_at')
    return render(request, 'booking/manage_bookings.html', {'bookings': bookings})

@user_passes_test(is_admin)
def approve_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.status = 'approved'
    booking.approved_by = request.user
    booking.save()
    messages.success(request, f'Booking for {booking.tenant.name} approved!')
    return redirect('booking:manage_bookings')