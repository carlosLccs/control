import os
from django.shortcuts import render, redirect
from .models import Visitante
from .forms import VisitanteForm
from django.utils.timezone import now
from django.http import JsonResponse
from django.contrib import messages
from django.utils import timezone
from django.core.files.base import ContentFile
import base64
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.db import IntegrityError
from django.contrib.auth.decorators import login_required



def inicio(request):
    return render(request, 'inicio.html')

@login_required 
def registro_visitante(request):
    if request.method == 'POST':
        form = VisitanteForm(request.POST)
        foto_data = request.POST.get('foto')  # Viene como base64 desde JS

        if form.is_valid():
            visitante = form.save(commit=False)
            visitante.fecha = timezone.now().date()
            visitante.hora = timezone.now().time()

            if foto_data:
                try:
                    format, imgstr = foto_data.split(';base64,')
                    ext = format.split('/')[-1]
                    data = ContentFile(base64.b64decode(imgstr), name=f"{visitante.cedula}.{ext}")
                    visitante.foto = data
                except Exception as e:
                    messages.error(request, "Hubo un error al procesar la foto.")
                    return render(request, 'registro.html', {'form': form})

            visitante.save()
            messages.success(request, "✅ Registro guardado exitosamente.")
            return redirect('registro_visitante')

    else:
        form = VisitanteForm()

    return render(request, 'registro.html', {'form': form})

@login_required
def busqueda_visitantes(request):
    resultados = []
    if 'fecha_inicio' in request.GET and 'fecha_fin' in request.GET:
        fecha_inicio = request.GET['fecha_inicio']
        fecha_fin = request.GET['fecha_fin']
        resultados = Visitante.objects.filter(fecha__range=[fecha_inicio, fecha_fin])

    return render(request, 'busqueda.html', {
        'resultados': resultados
    })

def signup(request):
    if request.method == 'GET':
        return render(request, 'signup.html',
                      {'form': UserCreationForm})
    else:
        if request.POST['password1'] == request.POST['password2']:
            try:
                user = User.objects.create_user(username=request.POST['username'],
                password=request.POST['password1'])
                user.save()
                login(request, user)
                return redirect('registro_visitante')
            except IntegrityError:
                return render(request, 'signup.html',
                      {'form': UserCreationForm,
                       'error': 'el usuario ya existe'})
        return render(request, 'signup.html',
                      {'form': UserCreationForm,
                       'error': 'la clave no coincide'})
    
def signin(request):   
    if request.method == 'GET':
        return render(request, 'signin.html',
                  {'form': AuthenticationForm}) 
    else:
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user is None:
            return render(request, 'signin.html',{'form': AuthenticationForm, 
                          'error': 'el usuario o contraseña es incorrecta'}) 
        else:
            login(request, user)
            return redirect('registro_visitante')    
        
@login_required         
def signout(request):
    logout(request)
    return redirect('inicio') 