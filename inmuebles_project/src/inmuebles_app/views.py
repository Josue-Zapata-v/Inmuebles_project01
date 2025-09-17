from django.shortcuts import render, redirect
from .models import Propiedades, Propietarios
# Create your views here.

def listar_propietario(request):
    propietario = Propietarios.objects.all()
    return render(request, 'propietarios_list.html', {'propietario': propietario})

def crear_propietario(request):
    if request.method == 'POST':
        nombre = request.POST.get("nombre")
        dni = request.POST.get("dni")

        Propietarios.objects.create(nombre=nombre, dni=dni)

        return redirect('listar_propietario')
    return render(request, 'crear_propietario.html')