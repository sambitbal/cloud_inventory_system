from django.urls import path
from . import views

app_name = 'billing'

urlpatterns = [
    path('cloud-costs/', views.cloud_costs, name='cloud_costs'),
    path('tenant-costs/', views.tenant_costs, name='tenant_costs'),
    path('my-invoices/', views.my_invoices, name='my_invoices'),
]