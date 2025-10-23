# Importo formularios de Django
from django import forms
# Importo mi modelo Curso
from .models import Curso

class CursoForm(forms.ModelForm):   # Aqui creamos el formulario basado en el modelo Curso 

    class Meta:    # Clase "Meta" para decir modelo y campos que voy a utilizar
        model = Curso
        fields = ["nombre", "proveedor", "duracion_horas"]
