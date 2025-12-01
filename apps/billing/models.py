from django.db import models
from django.contrib.auth import get_user_model
from apps.inventory.models import Cloud, Tenant
from apps.booking.models import Booking

User = get_user_model()

class CloudCost(models.Model):
    cloud = models.ForeignKey(Cloud, on_delete=models.CASCADE)
    month = models.DateField()
    total_hours = models.DecimalField(max_digits=10, decimal_places=2)
    total_cost = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['cloud', 'month']
    
    def __str__(self):
        return f"{self.cloud.name} - {self.month.strftime('%Y-%m')}"

class TenantCost(models.Model):
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    month = models.DateField()
    total_hours = models.DecimalField(max_digits=10, decimal_places=2)
    total_cost = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['tenant', 'month']
    
    def __str__(self):
        return f"{self.tenant.name} - {self.month.strftime('%Y-%m')}"

class Invoice(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    paid = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Invoice #{self.id} - {self.user.username}"