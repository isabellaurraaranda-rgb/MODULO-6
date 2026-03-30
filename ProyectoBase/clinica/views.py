from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Paciente, Doctor, HoraMedica
from .forms import PacienteForm, DoctorForm, HoraMedicaForm

# LOGIN
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('panel')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    return render(request, 'clinica/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

# PANEL
@login_required
def panel(request):
    return render(request, 'clinica/panel.html', {
        'total_pacientes': Paciente.objects.count(),
        'total_doctores': Doctor.objects.count(),
        'total_horas': HoraMedica.objects.count(),
    })

# PACIENTES
@login_required
def paciente_lista(request):
    pacientes = Paciente.objects.all()
    return render(request, 'clinica/paciente_lista.html', {'pacientes': pacientes})

@login_required
def paciente_crear(request):
    form = PacienteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('paciente_lista')
    return render(request, 'clinica/formulario.html', {'form': form, 'titulo': 'Registrar Paciente'})

@login_required
def paciente_eliminar(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    paciente.delete()
    return redirect('paciente_lista')

# DOCTORES
@login_required
def doctor_lista(request):
    doctores = Doctor.objects.all()
    return render(request, 'clinica/doctor_lista.html', {'doctores': doctores})

@login_required
def doctor_crear(request):
    form = DoctorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('doctor_lista')
    return render(request, 'clinica/formulario.html', {'form': form, 'titulo': 'Registrar Doctor'})

@login_required
def doctor_editar(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    form = DoctorForm(request.POST or None, instance=doctor)
    if form.is_valid():
        form.save()
        return redirect('doctor_lista')
    return render(request, 'clinica/formulario.html', {'form': form, 'titulo': 'Modificar Doctor'})

@login_required
def doctor_eliminar(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    doctor.delete()
    return redirect('doctor_lista')

# HORAS MÉDICAS
@login_required
def hora_lista(request):
    horas = HoraMedica.objects.all()
    return render(request, 'clinica/hora_lista.html', {'horas': horas})

@login_required
def hora_crear(request):
    form = HoraMedicaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('hora_lista')
    return render(request, 'clinica/formulario.html', {'form': form, 'titulo': 'Registrar Hora Médica'})

@login_required
def hora_editar(request, pk):
    hora = get_object_or_404(HoraMedica, pk=pk)
    form = HoraMedicaForm(request.POST or None, instance=hora)
    if form.is_valid():
        form.save()
        return redirect('hora_lista')
    return render(request, 'clinica/formulario.html', {'form': form, 'titulo': 'Modificar Hora Médica'})

@login_required
def hora_eliminar(request, pk):
    hora = get_object_or_404(HoraMedica, pk=pk)
    hora.delete()
    return redirect('hora_lista')