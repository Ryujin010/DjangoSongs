from django.shortcuts import render, redirect, get_object_or_404
from canciones.services.song_service import (
    obtener_todas,
    crear_cancion,
    actualizar_cancion,
    eliminar_cancion
)
from .forms import CancionForm
from .models import Cancion


def index(request):
    canciones = obtener_todas()
    context = {'canciones': canciones}
    return render(request, 'index.html', context)


def crear(request):
    if request.method == 'POST':
        form = CancionForm(request.POST)
        if form.is_valid():
            crear_cancion(form.cleaned_data)
            return redirect('index')
    else:
        form = CancionForm()

    return render(request, 'canciones_form.html', {
        'form': form,
        'modo': 'crear'
    })


def editar(request, id):
    cancion = get_object_or_404(Cancion, id=id)

    if request.method == 'POST':
        form = CancionForm(request.POST)
        if form.is_valid():
            actualizar_cancion(id, form.cleaned_data)
            return redirect('index')
    else:
        form = CancionForm(initial={
            'titulo': cancion.titulo,
            'artista': cancion.artista,
            'popularidad': cancion.popularidad
        })

    return render(request, 'canciones_form.html', {
        'form': form,
        'modo': 'editar'
    })


def eliminar(request, id):
    if request.method == 'POST':
        eliminar_cancion(id)
        return redirect('index')

    return redirect('index')