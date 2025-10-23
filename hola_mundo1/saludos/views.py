# 1) Importamos "render" para devolver plantillas HTML
from django.shortcuts import render, redirect  #render arma una respuesta HTML a partir de una plantilla.

# 2) Vista para /saludos/  (página simple)
def index(request):    #index es una función que recibe la petición y representará la portada de la app.
    nombre = request.GET.get('nombre')  #Obtenemos el parámetro "nombre" de la URL si existe.
    if nombre:   #Si el parámetro "nombre" existe en la URL...
        return redirect('saludos-hola', nombre=nombre)  #Redirigimos a la vista hola_persona con el nombre como argumento.
    return render(request, 'saludos/index.html')  #Si no hay parámetro, mostramos la página de inicio.    


    # 3) Devolvemos una respuesta HTML básica sin plantilla
    return render(request, 'saludos/index.html')  #Devolvemos la plantilla saludos/index.html.

# 4) Vista para /saludos/<nombre>/  (con parámetro)
def hola_persona(request, nombre):    #hola_persona recibirá un parámetro de la URL llamado nombre

    # 5) Pasamos "nombre" al template como contexto
    contexto = {"nombre": nombre}   #Construimos un diccionario contexto con datos para el template.

    # 6) Renderizamos la plantilla "hola.html" con el contexto
    return render(request, 'saludos/hola.html', contexto)  #enderizamos la plantilla saludos/hola.html y le pasamos el contexto.

