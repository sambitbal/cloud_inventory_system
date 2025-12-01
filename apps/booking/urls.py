from django.urls import path
from . import views

app_name = 'booking'

urlpatterns = [
    path('available/', views.available_tenants, name='available_tenants'),
    path('create/', views.create_booking, name='create_booking'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('manage/', views.manage_bookings, name='manage_bookings'),
    path('approve/<int:booking_id>/', views.approve_booking, name='approve_booking'),
]