from django.db import models
from django.contrib.auth import get_user_model
from apps.inventory.models import Tenant

User = get_user_model()

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('active', 'Active'),
        ('completed', 'Completed'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    purpose = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_bookings')
    
    def __str__(self):
        return f"{self.user.username} - {self.tenant.name}"
    
    @property
    def duration_hours(self):
        return (self.end_date - self.start_date).total_seconds() / 3600
    
    @property
    def total_cost(self):
        return self.tenant.hourly_cost * self.duration_hours