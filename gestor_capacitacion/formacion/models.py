from django.db import models

class Curso(models.Model):   # Defino una tabla llamada "Curso"
    
    nombre = models.CharField(max_length=160)     # ara ingresar una texto con maxiimo hasta 160 caracteres
    proveedor = models.CharField(max_length=160, blank=True)  # ingresar quien sara el curso y puede quedar vacío con "blank=True"
    duracion_horas = models.PositiveIntegerField(default=1)   # "duracion_horas" restringir a ingresar solo números positivos 

    # ordenar cuando ingrese la lista cursos
    class Meta:
        ordering = ["nombre"]

    # Cómo quiero que se vea el curso como texto
    def __str__(self):
        return self.nombre

