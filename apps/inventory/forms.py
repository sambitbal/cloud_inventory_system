from django import forms
from .models import Cloud, Tenant

class CloudForm(forms.ModelForm):
    class Meta:
        model = Cloud
        fields = ['name', 'provider', 'region', 'total_cpu', 'total_ram', 'total_storage', 'hourly_rate']
        widgets = {
            'hourly_rate': forms.NumberInput(attrs={'step': '0.01'}),
        }

class TenantForm(forms.ModelForm):
    class Meta:
        model = Tenant
        fields = ['name', 'cloud', 'allocated_cpu', 'allocated_ram', 'allocated_storage']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['cloud'].queryset = Cloud.objects.filter(is_active=True)