from django.urls import path
from . import views

app_name = "formacion"   # deja usar nombres :curso-lista en {% url ... %}

# rutas del CRUD
urlpatterns = [
    path("cursos/", views.lista_cursos, name="curso-lista"),   # /formacion/cursos/ 
    path("cursos/nuevo/", views.crear_curso, name="curso-crear"),   # /formacion/cursos/nuevo/
    path("cursos/<int:pk>/editar/", views.editar_curso, name="curso-editar"),  # /formacion/cursos/5/editar/
    path("cursos/<int:pk>/eliminar/", views.eliminar_curso, name="curso-eliminar"),  # /formacion/cursos/5/eliminar/
]
