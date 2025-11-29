from django.shortcuts import render, redirect, get_object_or_404
from .models import Voluntario, Evento
from .forms import VoluntarioForm, EventoForm

def index(request):
    return render(request, 'gestion/index.html')

# --- CRUD VOLUNTARIOS ---

def lista_voluntarios(request):
    voluntarios = Voluntario.objects.all()
    return render(request, 'gestion/lista_voluntarios.html', {'voluntarios': voluntarios})

def crear_voluntario(request):
    if request.method == 'POST':
        form = VoluntarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_voluntarios')
    else:
        form = VoluntarioForm()
    return render(request, 'gestion/voluntario_form.html', {'form': form})

def editar_voluntario(request, id):
    voluntario = get_object_or_404(Voluntario, id=id)
    if request.method == 'POST':
        form = VoluntarioForm(request.POST, instance=voluntario)
        if form.is_valid():
            form.save()
            return redirect('lista_voluntarios')
    else:
        form = VoluntarioForm(instance=voluntario)
    return render(request, 'gestion/voluntario_form.html', {'form': form})

def eliminar_voluntario(request, id):
    voluntario = get_object_or_404(Voluntario, id=id)
    if request.method == 'POST':
        voluntario.delete()
        return redirect('lista_voluntarios')
    return render(request, 'gestion/confirmar_eliminar.html', {'objeto': voluntario})

# --- EVENTOS (Solo lista y crear para el ejemplo rápido) ---
def lista_eventos(request):
    eventos = Evento.objects.all()
    return render(request, 'gestion/lista_eventos.html', {'eventos': eventos})

def crear_evento(request):
    if request.method == 'POST':
        form = EventoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_eventos')
    else:
        form = EventoForm()
    return render(request, 'gestion/evento_form.html', {'form': form})