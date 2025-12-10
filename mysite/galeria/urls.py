from django.urls import path
from .views import (
    HomeView,
    ArtistaListView, ArtistaDetailView, ArtistaCreateView, ArtistaUpdateView, ArtistaDeleteView,
    ObraArteListView, ObraArteDetailView, ObraArteCreateView, ObraArteUpdateView, ObraArteDeleteView,
    ExposicionListView, ExposicionDetailView, ExposicionCreateView, ExposicionUpdateView, ExposicionDeleteView,
    ObraExposicionListView, ObraExposicionDetailView, ObraExposicionCreateView, ObraExposicionUpdateView, ObraExposicionDeleteView,
    ClienteListView, ClienteDetailView, ClienteCreateView, ClienteUpdateView, ClienteDeleteView,
    VentaListView, VentaDetailView, VentaCreateView, VentaUpdateView, VentaDeleteView,
    EmpleadoListView, EmpleadoDetailView, EmpleadoCreateView, EmpleadoUpdateView, EmpleadoDeleteView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    # Artistas
    path('artistas/', ArtistaListView.as_view(), name='artistas'),
    path('artistas/<int:pk>/', ArtistaDetailView.as_view(), name='artista_detail'),
    path('artistas/crear/', ArtistaCreateView.as_view(), name='artista_create'),
    path('artistas/<int:pk>/editar/', ArtistaUpdateView.as_view(), name='artista_update'),
    path('artistas/<int:pk>/eliminar/', ArtistaDeleteView.as_view(), name='artista_delete'),

    # Obras de Arte
    path('obras/', ObraArteListView.as_view(), name='obras_arte'),
    path('obras/<int:pk>/', ObraArteDetailView.as_view(), name='obra_arte_detail'),
    path('obras/crear/', ObraArteCreateView.as_view(), name='obra_arte_create'),
    path('obras/<int:pk>/editar/', ObraArteUpdateView.as_view(), name='obra_arte_update'),
    path('obras/<int:pk>/eliminar/', ObraArteDeleteView.as_view(), name='obra_arte_delete'),

    # Exposiciones
    path('exposiciones/', ExposicionListView.as_view(), name='exposiciones'),
    path('exposiciones/<int:pk>/', ExposicionDetailView.as_view(), name='exposicion_detail'),
    path('exposiciones/crear/', ExposicionCreateView.as_view(), name='exposicion_create'),
    path('exposiciones/<int:pk>/editar/', ExposicionUpdateView.as_view(), name='exposicion_update'),
    path('exposiciones/<int:pk>/eliminar/', ExposicionDeleteView.as_view(), name='exposicion_delete'),

    # Obras en Exposición
    path('obras_exposicion/', ObraExposicionListView.as_view(), name='obras_exposicion'),
    path('obras_exposicion/<int:pk>/', ObraExposicionDetailView.as_view(), name='obra_exposicion_detail'),
    path('obras_exposicion/crear/', ObraExposicionCreateView.as_view(), name='obra_exposicion_create'),
    path('obras_exposicion/<int:pk>/editar/', ObraExposicionUpdateView.as_view(), name='obra_exposicion_update'),
    path('obras_exposicion/<int:pk>/eliminar/', ObraExposicionDeleteView.as_view(), name='obra_exposicion_delete'),

    # Clientes
    path('clientes/', ClienteListView.as_view(), name='clientes'),
    path('clientes/<int:pk>/', ClienteDetailView.as_view(), name='cliente_detail'),
    path('clientes/crear/', ClienteCreateView.as_view(), name='cliente_create'),
    path('clientes/<int:pk>/editar/', ClienteUpdateView.as_view(), name='cliente_update'),
    path('clientes/<int:pk>/eliminar/', ClienteDeleteView.as_view(), name='cliente_delete'),

    # Ventas
    path('ventas/', VentaListView.as_view(), name='ventas'),
    path('ventas/<int:pk>/', VentaDetailView.as_view(), name='venta_detail'),
    path('ventas/crear/', VentaCreateView.as_view(), name='venta_create'),
    path('ventas/<int:pk>/editar/', VentaUpdateView.as_view(), name='venta_update'),
    path('ventas/<int:pk>/eliminar/', VentaDeleteView.as_view(), name='venta_delete'),

    # Empleados
    path('empleados/', EmpleadoListView.as_view(), name='empleados'),
    path('empleados/<int:pk>/', EmpleadoDetailView.as_view(), name='empleado_detail'),
    path('empleados/crear/', EmpleadoCreateView.as_view(), name='empleado_create'),
    path('empleados/<int:pk>/editar/', EmpleadoUpdateView.as_view(), name='empleado_update'),
    path('empleados/<int:pk>/eliminar/', EmpleadoDeleteView.as_view(), name='empleado_delete'),
]
