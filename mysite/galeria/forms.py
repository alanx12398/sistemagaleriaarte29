from django import forms
from .models import Obra_Arte, Artista, Exposicion, Obra_Exposicion, Cliente_Galeria, Empleado_Galeria, Venta_Obra

class ObraArteForm(forms.ModelForm):
    class Meta:
        model = Obra_Arte
        fields = '__all__'
        widgets = {
            'fecha_adquisicion': forms.DateInput(attrs={'type': 'date'}),
        }

class ArtistaForm(forms.ModelForm):
    class Meta:
        model = Artista
        fields = '__all__'
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'}),
            'fecha_fallecimiento': forms.DateInput(attrs={'type': 'date'}),
        }

class ExposicionForm(forms.ModelForm):
    class Meta:
        model = Exposicion
        fields = '__all__'
        widgets = {
            'fecha_inicio': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'fecha_fin': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

class ObraExposicionForm(forms.ModelForm):
    class Meta:
        model = Obra_Exposicion
        fields = '__all__'
        widgets = {
            'fecha_montaje': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'fecha_desmontaje': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

class ClienteGaleriaForm(forms.ModelForm):
    class Meta:
        model = Cliente_Galeria
        fields = '__all__'
        widgets = {
            'fecha_registro': forms.DateInput(attrs={'type': 'date'}),
        }

class EmpleadoGaleriaForm(forms.ModelForm):
    class Meta:
        model = Empleado_Galeria
        fields = '__all__'
        widgets = {
            'fecha_contratacion': forms.DateInput(attrs={'type': 'date'}),
        }

class VentaForm(forms.ModelForm):
    class Meta:
        model = Venta_Obra
        fields = '__all__'
        widgets = {
            'fecha_venta': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'fecha_entrega_obra': forms.DateInput(attrs={'type': 'date'}),
        }
