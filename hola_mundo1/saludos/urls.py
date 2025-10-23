# 1) Importamos "path" para definir rutas
from django.urls import path   #path nos deja declarar rutas legibles.
# 2) Importamos nuestras vistas locales
from . import views  #mportamos el módulo views de esta misma app.

# 3) Lista de patrones de URL de esta app
urlpatterns = [    
    # 4) /saludos/ -> ejecuta views.index
    path('', views.index, name='saludos-index'),   #Cadena vacía '' significa la raíz de esta app: /saludos/.
    # 5) /saludos/<nombre>/ -> ejecuta views.hola_persona y captura el parámetro
    path('<str:nombre>/', views.hola_persona, name='saludos-hola'), #<str:nombre> define un conversor: captura lo que venga en la URL como str y se lo pasa a la vista como argumento nombre.
]