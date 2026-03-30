from django.contrib import admin
from .models import Paciente, Doctor, HoraMedica

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'apellido', 'edad', 'fecha_nacimiento']
    search_fields = ['nombre', 'apellido']

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'apellido', 'especialidad', 'edad']
    search_fields = ['nombre', 'apellido', 'especialidad']

@admin.register(HoraMedica)
class HoraMedicaAdmin(admin.ModelAdmin):
    list_display = ['paciente', 'doctor', 'fecha', 'hora', 'motivo']
    list_filter = ['fecha', 'doctor']