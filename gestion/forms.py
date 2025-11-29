from django import forms
from .models import Voluntario, Evento

class VoluntarioForm(forms.ModelForm):
    class Meta:
        model = Voluntario
        fields = '__all__' # Incluye todos los campos automáticamente

class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = '__all__'
        widgets = {
            # Esto hace que salga un calendario en el HTML
            'fecha': forms.DateInput(attrs={'type': 'date'}),
            # Esto permite seleccionar varios voluntarios con casillas
            'voluntarios': forms.CheckboxSelectMultiple()
        }