from django.shortcuts import render, redirect, get_object
from .models import Curso    # Importar el modelo Curso
from .forms import CursoForm  # Importo mi formulario   

def lista_cursos(request):   # enlistar cursos
    cursos = Curso.objects.all()   # todos los cursos ahacia la base de datos
    # Le envío la lista al template y lo dibujo
    return render(request, "formacion/curso_lista.html", {"cursos": cursos})

# CREAR curso (CREATE)
def crear_curso(request):
    
    if request.method == "POST":  # Si el método es POST, significa que el usuario envió el formulario  
        form = CursoForm(request.POST)  # Llenar el formulario con los datos que vinieron en la petición  
        if form.is_valid():   # Validar que este correcto el formulario   
            form.save()   # Guardar en la base el nuevo curso      
            return redirect("formacion:curso-lista")    # Volver a la lista de cursos
    else:
        form = CursoForm()
    
    return render(request, "formacion/curso_form.html", {"form": form, "modo": "crear"}) # Muestra elformulario (template) 

def editar_curso(request, pk):
    
    curso = get_object(Curso, pk=pk)  # Busca el curso por su id (pk)
    if request.method == "POST":
        form = CursoForm(request.POST, instance=curso)  # ingresa  uevos datos en el formulario
        if form.is_valid():   #validar
            form.save()
            return redirect("formacion:curso-lista")
    else:
        form = CursoForm(instance=curso)   
    return render(request, "formacion/curso_form.html", {"form": form, "modo": "editar"}) # indica "editar"

def eliminar_curso(request, pk):   # ELIMINAR curso
    curso = get_object(Curso, pk=pk)  # Buscar curso
    if request.method == "POST":
        curso.delete()   # Borrar curso y envia a la lista
        return redirect("formacion:curso-lista")
    return render(request, "formacion/curso_confirmar_eliminar.html", {"curso": curso})  # validar
