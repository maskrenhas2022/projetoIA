from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.http import require_POST

from .forms import CadastroUsuarioForm, LoginForm


def cadastro(request):
    if request.method == 'POST':
        form = CadastroUsuarioForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Cadastro realizado com sucesso! Você já pode acessar sua conta.'
            )

            return redirect('login')

    else:
        form = CadastroUsuarioForm()

    return render(
        request,
        'accounts/cadastro.html',
        {'form': form}
    )


def entrar(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']
            senha = form.cleaned_data['senha']

            usuario = authenticate(
                request,
                username=email,
                password=senha
            )

            if usuario is not None:
                login(request, usuario)
                return redirect('dashboard')

            messages.error(
                request,
                'E-mail ou senha incorretos.'
            )

    else:
        form = LoginForm()

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )


@require_POST
def sair(request):
    logout(request)
    return redirect('login')
