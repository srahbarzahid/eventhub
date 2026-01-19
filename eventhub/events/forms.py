from django import forms
from .models import Event

class EventForm(forms.ModelForm):#forms.ModelForm is a special Django class that automatically creates a form from a model.
    date = forms.DateField(
    widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
     )
    time = forms.TimeField(
    widget=forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'})
     )
    
    class Meta:# meta is considered a settings for your model or form”
        model=Event
        fields=['title','date','time','venue','description','is_active']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'venue': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }

    