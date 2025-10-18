from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria

def home(request):
    productos = Producto.objects.all().order_by('-fecha_creacion')
    categorias = Categoria.objects.all()
    return render(request, 'home.html', {
        'productos': productos,
        'categorias': categorias
    })

def por_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    productos = Producto.objects.filter(categoria=categoria)
    categorias = Categoria.objects.all()
    return render(request, 'categoria.html', {
        'productos': productos,
        'categoria_actual': categoria,
        'categorias': categorias
    })

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    return render(request, 'detalle.html', {'producto': producto})