from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import transaction

from .models import Perfil


class CadastroUsuarioForm(forms.ModelForm):

    email = forms.EmailField(label='E-mail')

    senha = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput
    )

    confirmar_senha = forms.CharField(
        label='Confirmar senha',
        widget=forms.PasswordInput
    )

    class Meta:
        model = Perfil

        fields = [
            'nome_completo',
            'cpf',
            'telefone',
            'data_nascimento',
            'endereco',
            'cidade',
            'estado',
        ]

        widgets = {
            'data_nascimento': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(username__iexact=email).exists():
            raise ValidationError(
                'Este e-mail já está cadastrado.'
            )

        return email

    def clean(self):
        dados = super().clean()

        senha = dados.get('senha')
        confirmar = dados.get('confirmar_senha')

        if senha and confirmar and senha != confirmar:
            self.add_error(
                'confirmar_senha',
                'As senhas não são iguais.'
            )

        if senha:
            try:
                validate_password(senha)
            except ValidationError as erro:
                self.add_error('senha', erro)

        return dados

    @transaction.atomic
    def save(self, commit=True):
        perfil = super().save(commit=False)

        if commit:
            email = self.cleaned_data['email']

            usuario = User.objects.create_user(
                username=email,
                email=email,
                password=self.cleaned_data['senha']
            )

            perfil.usuario = usuario
            perfil.tipo = 'PACIENTE'
            perfil.save()

        return perfil
class LoginForm(forms.Form):
    email = forms.EmailField(
        label='E-mail',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite seu e-mail'
        })
    )

    senha = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite sua senha'
        })
    )
