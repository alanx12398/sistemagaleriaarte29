from django.contrib import admin
from .models import Artista, Obra_Arte, Exposicion, Cliente_Galeria, Empleado_Galeria, Venta_Obra, Obra_Exposicion

admin.site.register(Artista)
admin.site.register(Obra_Arte)
admin.site.register(Exposicion)
admin.site.register(Cliente_Galeria)
admin.site.register(Empleado_Galeria)
admin.site.register(Venta_Obra)
admin.site.register(Obra_Exposicion)
