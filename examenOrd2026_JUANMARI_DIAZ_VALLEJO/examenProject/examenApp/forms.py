from django import forms
from .models import *

class JovenForm(forms.ModelForm):
    class Meta:
        model = Joven
        fields = '__all__'
        
class SolicitudForm(forms.ModelForm):
    class Meta:
        model = Solicitud
        fields = '__all__'
