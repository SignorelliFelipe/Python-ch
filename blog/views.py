from django.shortcuts import render
from .forms import AutorForm, CategoriaForm, PostForm, BusquedaForm
from .models import Post


def crear_autor(request):
    form = AutorForm(request.POST or None)
    if form.is_valid():
        form.save()
    return render(request, "blog/crear_autor.html", {"form": form})


def crear_categoria(request):
    form = CategoriaForm(request.POST or None)
    if form.is_valid():
        form.save()
    return render(request, "blog/crear_categoria.html", {"form": form})


def crear_post(request):
    form = PostForm(request.POST or None)
    if form.is_valid():
        form.save()
    return render(request, "blog/crear_post.html", {"form": form})


def buscar(request):
    resultados = None

    if request.GET.get("titulo"):
        titulo = request.GET["titulo"]
        resultados = Post.objects.filter(titulo__icontains=titulo)

    form = BusquedaForm()

    return render(request, "blog/buscar.html", {
        "form": form,
        "resultados": resultados
    })

from django.shortcuts import get_object_or_404

def detalle_post(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, "blog/detalle_post.html", {"post": post})