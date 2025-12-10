from django.urls import reverse_lazy
from django.shortcuts import render
from django.views.generic import ListView, DetailView, TemplateView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from .models import Artista, Obra_Arte, Exposicion, Obra_Exposicion, Cliente_Galeria, Venta_Obra, Empleado_Galeria
from .forms import ArtistaForm, ObraArteForm, ExposicionForm, ObraExposicionForm, ClienteGaleriaForm, EmpleadoGaleriaForm, VentaForm

class HomeView(TemplateView):
    template_name = 'galeria/home.html'

# Vistas de Artista
class ArtistaListView(ListView):
    model = Artista
    template_name = 'galeria/artistas/artistas.html'
    context_object_name = 'artistas'

class ArtistaDetailView(DetailView):
    model = Artista
    template_name = 'galeria/artistas/detalle_artista.html'
    context_object_name = 'artista'

class ArtistaCreateView(CreateView):
    model = Artista
    form_class = ArtistaForm
    template_name = 'galeria/artistas/crear_artista.html'
    success_url = reverse_lazy('artistas')

class ArtistaUpdateView(UpdateView):
    model = Artista
    form_class = ArtistaForm
    template_name = 'galeria/artistas/crear_artista.html'
    success_url = reverse_lazy('artistas')

class ArtistaDeleteView(DeleteView):
    model = Artista
    template_name = 'galeria/artistas/eliminar_artista.html'
    success_url = reverse_lazy('artistas')

# Vistas de Obra_Arte
class ObraArteListView(ListView):
    model = Obra_Arte
    template_name = 'galeria/obras_arte/obras_arte.html'
    context_object_name = 'obras_arte'

class ObraArteDetailView(DetailView):
    model = Obra_Arte
    template_name = 'galeria/obras_arte/detalle_obra_arte.html'
    context_object_name = 'obra'

class ObraArteCreateView(CreateView):
    model = Obra_Arte
    form_class = ObraArteForm
    template_name = 'galeria/obras_arte/formulario_obra_arte.html'
    success_url = reverse_lazy('obras_arte')

class ObraArteUpdateView(UpdateView):
    model = Obra_Arte
    form_class = ObraArteForm
    template_name = 'galeria/obras_arte/formulario_obra_arte.html'
    success_url = reverse_lazy('obras_arte')

class ObraArteDeleteView(DeleteView):
    model = Obra_Arte
    template_name = 'galeria/obras_arte/confirmar_eliminacion_obra_arte.html'
    success_url = reverse_lazy('obras_arte')

# Vistas de Exposicion
class ExposicionListView(ListView):
    model = Exposicion
    template_name = 'galeria/exposiciones/exposiciones.html'
    context_object_name = 'exposiciones'

class ExposicionDetailView(DetailView):
    model = Exposicion
    template_name = 'galeria/exposiciones/detalle_exposicion.html'
    context_object_name = 'exposicion'

class ExposicionCreateView(CreateView):
    model = Exposicion
    form_class = ExposicionForm
    template_name = 'galeria/exposiciones/formulario_exposicion.html'
    success_url = reverse_lazy('exposiciones')

class ExposicionUpdateView(UpdateView):
    model = Exposicion
    form_class = ExposicionForm
    template_name = 'galeria/exposiciones/formulario_exposicion.html'
    success_url = reverse_lazy('exposiciones')

class ExposicionDeleteView(DeleteView):
    model = Exposicion
    template_name = 'galeria/exposiciones/confirmar_eliminacion_exposicion.html'
    success_url = reverse_lazy('exposiciones')

# Vistas de Obra_Exposicion
class ObraExposicionListView(ListView):
    model = Obra_Exposicion
    template_name = 'galeria/obras_exposicion/obras_exposicion.html'
    context_object_name = 'obras_exposicion'

class ObraExposicionDetailView(DetailView):
    model = Obra_Exposicion
    template_name = 'galeria/obras_exposicion/detalle_obra_exposicion.html'
    context_object_name = 'obra_exposicion'

class ObraExposicionCreateView(CreateView):
    model = Obra_Exposicion
    form_class = ObraExposicionForm
    template_name = 'galeria/obras_exposicion/formulario_obra_exposicion.html'
    success_url = reverse_lazy('obras_exposicion')

class ObraExposicionUpdateView(UpdateView):
    model = Obra_Exposicion
    form_class = ObraExposicionForm
    template_name = 'galeria/obras_exposicion/formulario_obra_exposicion.html'
    success_url = reverse_lazy('obras_exposicion')

class ObraExposicionDeleteView(DeleteView):
    model = Obra_Exposicion
    template_name = 'galeria/obras_exposicion/confirmar_eliminacion_obra_exposicion.html'
    success_url = reverse_lazy('obras_exposicion')

# Vistas de Cliente_Galeria
class ClienteListView(ListView):
    model = Cliente_Galeria
    template_name = 'galeria/clientes/clientes.html'
    context_object_name = 'clientes'

class ClienteDetailView(DetailView):
    model = Cliente_Galeria
    template_name = 'galeria/clientes/detalle_cliente.html'
    context_object_name = 'cliente'

class ClienteCreateView(CreateView):
    model = Cliente_Galeria
    form_class = ClienteGaleriaForm
    template_name = 'galeria/clientes/formulario_cliente.html'
    success_url = reverse_lazy('clientes')

class ClienteUpdateView(UpdateView):
    model = Cliente_Galeria
    form_class = ClienteGaleriaForm
    template_name = 'galeria/clientes/formulario_cliente.html'
    success_url = reverse_lazy('clientes')

class ClienteDeleteView(DeleteView):
    model = Cliente_Galeria
    template_name = 'galeria/clientes/confirmar_eliminacion_cliente.html'
    success_url = reverse_lazy('clientes')

# Vistas de Venta_Obra
class VentaListView(ListView):
    model = Venta_Obra
    template_name = 'galeria/ventas/ventas.html'
    context_object_name = 'ventas'

class VentaDetailView(DetailView):
    model = Venta_Obra
    template_name = 'galeria/ventas/detalle_venta.html'
    context_object_name = 'venta'

class VentaCreateView(CreateView):
    model = Venta_Obra
    form_class = VentaForm
    template_name = 'galeria/ventas/formulario_venta.html'
    success_url = reverse_lazy('ventas')

class VentaUpdateView(UpdateView):
    model = Venta_Obra
    form_class = VentaForm
    template_name = 'galeria/ventas/formulario_venta.html'
    success_url = reverse_lazy('ventas')

class VentaDeleteView(DeleteView):
    model = Venta_Obra
    template_name = 'galeria/ventas/confirmar_eliminacion_venta.html'
    success_url = reverse_lazy('ventas')

# Vistas de Empleado_Galeria
class EmpleadoListView(ListView):
    model = Empleado_Galeria
    template_name = 'galeria/empleados/empleados.html'
    context_object_name = 'empleados'

class EmpleadoDetailView(DetailView):
    model = Empleado_Galeria
    template_name = 'galeria/empleados/detalle_empleado.html'
    context_object_name = 'empleado'

class EmpleadoCreateView(CreateView):
    model = Empleado_Galeria
    form_class = EmpleadoGaleriaForm
    template_name = 'galeria/empleados/formulario_empleado.html'
    success_url = reverse_lazy('empleados')

class EmpleadoUpdateView(UpdateView):
    model = Empleado_Galeria
    form_class = EmpleadoGaleriaForm
    template_name = 'galeria/empleados/formulario_empleado.html'
    success_url = reverse_lazy('empleados')

class EmpleadoDeleteView(DeleteView):
    model = Empleado_Galeria
    template_name = 'galeria/empleados/confirmar_eliminacion_empleado.html'
    success_url = reverse_lazy('empleados')
