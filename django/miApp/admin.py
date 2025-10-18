from django.contrib import admin

from .models import Producto, Categoria

admin.site.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'categoria', 'stock', 'fecha_creacion']
    list_filter = ['categoria']
    search_fields = ['nombre', 'descripcion']
    list_editable = ['precio', 'stock']

admin.site.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre']