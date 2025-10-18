from django import forms
# from .models import Profile  # or whatever your model name is
from .models import booking

# class ProfileForm(forms.ModelForm):
#     class Meta:
#         model = Profile   # change if your model is named something else
#         fields = ['name', 'photo','lastname']

class dateinput(forms.DateInput):
    input_type = 'date'

class bookingform(forms.ModelForm):
    class Meta:
        model = booking
        fields = '__all__'
        
        widgets = {
            'booking_date' : dateinput(),
            'phone': forms.TextInput(attrs={
                'minlength': '10',
                'maxlength': '10',
                'pattern': '\d{10}',
                'placeholder': 'Enter 10-digit number'
            }),
            
        }