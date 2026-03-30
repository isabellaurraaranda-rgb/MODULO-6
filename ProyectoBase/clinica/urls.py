from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('panel/', views.panel, name='panel'),
    # Pacientes
    path('pacientes/', views.paciente_lista, name='paciente_lista'),
    path('pacientes/crear/', views.paciente_crear, name='paciente_crear'),
    path('pacientes/eliminar/<int:pk>/', views.paciente_eliminar, name='paciente_eliminar'),
    # Doctores
    path('doctores/', views.doctor_lista, name='doctor_lista'),
    path('doctores/crear/', views.doctor_crear, name='doctor_crear'),
    path('doctores/editar/<int:pk>/', views.doctor_editar, name='doctor_editar'),
    path('doctores/eliminar/<int:pk>/', views.doctor_eliminar, name='doctor_eliminar'),
    # Horas
    path('horas/', views.hora_lista, name='hora_lista'),
    path('horas/crear/', views.hora_crear, name='hora_crear'),
    path('horas/editar/<int:pk>/', views.hora_editar, name='hora_editar'),
    path('horas/eliminar/<int:pk>/', views.hora_eliminar, name='hora_eliminar'),
]