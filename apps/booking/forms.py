from django import forms
from .models import Booking
from apps.inventory.models import Tenant

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['tenant', 'start_date', 'end_date', 'purpose']
        widgets = {
            'start_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'purpose': forms.Textarea(attrs={'rows': 4}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['tenant'].queryset = Tenant.objects.filter(is_available=True)