from . import views
from django.urls import path

urlpatterns = [
    path('listado/', views.Lista.as_view(), name = 'listado'),
    path('detalle/<int:pk>', views.Detalle.as_view(), name = 'detalle'),
    path('crear/', views.Crear.as_view(), name = 'crear'),
    path('solicitud/', views.Solicitud.as_view(), name = 'solicitud')
]