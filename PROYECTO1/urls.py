"""
URL configuration for PROYECTO1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from saludo.views import saludo
from formularios.views import formularios
from formularios2.views import formularios2
from formularios3.views import formularios3
from formularios4.views import formularios4
from datos.views import datos



urlpatterns = [
    path('admin/', admin.site.urls),
    path ('saludo/',saludo),
    path ('FORMULARIO/',formularios),
    path ('FORMULARIO2/',formularios2),
    path ('FORMULARIO3/',formularios3),
    path ('FORMULARIO4/',formularios4),
    path ('DATOS/',datos)
]
