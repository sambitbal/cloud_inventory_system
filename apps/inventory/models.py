from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Cloud(models.Model):
    name = models.CharField(max_length=100)
    provider = models.CharField(max_length=50)
    region = models.CharField(max_length=50)
    total_cpu = models.IntegerField()
    total_ram = models.IntegerField()  # in GB
    total_storage = models.IntegerField()  # in GB
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.provider}"

class Tenant(models.Model):
    name = models.CharField(max_length=100)
    cloud = models.ForeignKey(Cloud, on_delete=models.CASCADE, related_name='tenants')
    allocated_cpu = models.IntegerField()
    allocated_ram = models.IntegerField()  # in GB
    allocated_storage = models.IntegerField()  # in GB
    assigned_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.cloud.name}"

    @property
    def hourly_cost(self):
        if self.cloud.total_cpu > 0:
            cpu_ratio = self.allocated_cpu / self.cloud.total_cpu
            ram_ratio = self.allocated_ram / self.cloud.total_ram
            storage_ratio = self.allocated_storage / self.cloud.total_storage
            avg_ratio = (cpu_ratio + ram_ratio + storage_ratio) / 3
            return float(self.cloud.hourly_rate) * avg_ratio
        return 0