from django.shortcuts import render


def index(request):
    return render(request, 'app_cristian/index.html')


def requerimiento1(request):
    return render(request, 'app_cristian/requerimiento1.html')


def requerimiento2(request):
    return render(request, 'app_cristian/requerimiento2.html')

def panel_profesional(request):
    return render(request, 'app_cristian/panel_profesional.html')

def perfil_profesional(request):
    mensaje_exito = None
    if request.method == 'POST':
        # Si el usuario está autenticado en Django, guardamos los datos reales
        if request.user.is_authenticated:
            request.user.first_name = request.POST.get('first_name', '')
            request.user.last_name = request.POST.get('last_name', '')
            request.user.email = request.POST.get('email', '')
            if hasattr(request.user, 'telefono'):
                request.user.telefono = request.POST.get('telefono', '')
            if hasattr(request.user, 'especialidad'):
                request.user.especialidad = request.POST.get('especialidad', '')
            if hasattr(request.user, 'horario_disponibilidad'):
                request.user.horario_disponibilidad = request.POST.get('horario', '')
            request.user.save()
        mensaje_exito = "Tus datos profesionales y horarios se han actualizado correctamente."

    return render(request, 'app_cristian/perfil_profesional.html', {
        'mensaje_exito': mensaje_exito
    })