from django.urls import path
from .import views

urlpatterns = [
    path('propietario/', views.listar_propietario, name='listar_propietario'),
    path('propietario/create/', views.crear_propietario, name='crear_propietario'),

]
