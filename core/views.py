from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import SinalVital
from .forms import SinalVitalForm


@login_required
def dashboard(request):
    perfil = request.user.perfil

    registros = SinalVital.objects.filter(
        paciente=perfil
    ).order_by('-data_registro')[:5]

    return render(request, 'core/dashboard.html', {
        'perfil': perfil,
        'registros': registros,
    })


@login_required
def registrar_sinais(request):
    perfil = request.user.perfil

    if perfil.tipo != 'PACIENTE':
        messages.error(
            request,
            'Somente pacientes podem registrar seus próprios sinais nesta etapa.'
        )
        return redirect('dashboard')

    if request.method == 'POST':
        form = SinalVitalForm(request.POST)

        if form.is_valid():
            registro = form.save(commit=False)
            registro.paciente = perfil
            registro.registrado_por = request.user
            registro.save()

            messages.success(request, 'Sinais vitais registrados com sucesso!')
            return redirect('historico_sinais')
    else:
        form = SinalVitalForm()

    return render(request, 'core/registrar_sinais.html', {
        'form': form,
        'perfil': perfil,
    })


@login_required
def historico_sinais(request):
    perfil = request.user.perfil

    registros = SinalVital.objects.filter(
        paciente=perfil
    ).order_by('-data_registro')

    return render(request, 'core/historico_sinais.html', {
        'registros': registros,
        'perfil': perfil,
    })
