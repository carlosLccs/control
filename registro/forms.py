from django import forms
from .models import Visitante

class VisitanteForm(forms.ModelForm):
    class Meta:
        model = Visitante
        fields = ['nombre_apellido', 'cedula','numero_celular','piso', 'direccion', 'observacion']
        widgets = {
            'nombre_apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'cedula': forms.TextInput(attrs={'class': 'form-control'}),
            'numero_celular': forms.TextInput(attrs={'class': 'form-control'}),
            'piso': forms.Select(attrs={
                'id': 'id_piso',
                'onchange': 'actualizarDirecciones()'
            }),
            'direccion': forms.Select(attrs={'id': 'id_direccion'}),
            'observacion': forms.TextInput(attrs={'class': 'form-control'}),
            
        }
        
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Inicializar las opciones de dirección basadas en el piso seleccionado
        if 'piso' in self.data:
            try:
                piso = int(self.data.get('piso'))
                self.fields['direccion'].choices = Visitante().get_direcciones_choices()
            except (ValueError, TypeError):
                pass
        elif self.instance.pk:
            self.fields['direccion'].choices = self.instance.get_direcciones_choices()
        else:
            self.fields['direccion'].choices = []    