from django.urls import path
from . import views

urlpatterns = [
    path("autor/", views.crear_autor),
    path("categoria/", views.crear_categoria),
    path("post/", views.crear_post),
    path("buscar/", views.buscar),
    path("post/<int:id>/", views.detalle_post),
]
