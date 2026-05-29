from django.shortcuts import render
from django.urls import reverse_lazy
from .models import *
from django.views.generic import CreateView, ListView, DetailView
from .forms import *


# Create your views here.


class Lista(ListView):
    model = Joven
    template_name = 'listado.html'


class Detalle(DetailView):
    model = Solicitud
    model = Joven
    template_name = 'detalle.html'
    
    
class Crear(CreateView):
    model = Joven
    template_name = 'crear.html'
    form_class = JovenForm
    success_url = reverse_lazy('listado')
    
class Solicitud(CreateView):
    model = Solicitud
    template_name = 'solicitud.html'
    form_class = SolicitudForm
    success_url = reverse_lazy('listado')