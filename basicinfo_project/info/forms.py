from django import forms
from .models import Basic_Info

class BasicInfoForm(forms.ModelForm):
    class Meta:
        model = Basic_Info
        fields = ['name', 'occupation', 'age']