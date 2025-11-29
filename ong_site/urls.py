"""
URL configuration for ong_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from gestion import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),

    # Rutas para Voluntarios
    path('voluntarios/', views.lista_voluntarios, name='lista_voluntarios'),
    path('voluntarios/nuevo/', views.crear_voluntario, name='crear_voluntario'),
    # Nota el <int:id>, eso es el paso de parámetros (Ejercicio 5)
    path('voluntarios/editar/<int:id>/', views.editar_voluntario, name='editar_voluntario'),
    path('voluntarios/eliminar/<int:id>/', views.eliminar_voluntario, name='eliminar_voluntario'),

    # Rutas para Eventos
    path('eventos/', views.lista_eventos, name='lista_eventos'),
    path('eventos/nuevo/', views.crear_evento, name='crear_evento'),
]