from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('clouds/', views.cloud_list, name='cloud_list'),
    path('clouds/create/', views.cloud_create, name='cloud_create'),
    path('tenants/create/', views.tenant_create, name='tenant_create'),
]