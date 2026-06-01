from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):
    check_in = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        required=True
    )
    check_out = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        required=True
    )
    
    class Meta:
        model = Booking
        fields = ['guest_name', 'email', 'phone', 'branch', 'room_type', 'check_in', 'check_out']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make branch and room_type optional
        self.fields['branch'].required = False
        self.fields['room_type'].required = False
