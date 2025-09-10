# tienda/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.producto_list, name='producto_list'),
    path('agregar/', views.producto_create, name='producto_create'),
    path('editar/<int:pk>/', views.producto_edit, name='producto_edit'),
    path('eliminar/<int:pk>/', views.producto_delete, name='producto_delete'),
]
