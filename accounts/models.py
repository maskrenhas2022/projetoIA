from django.db import models
from django.contrib.auth.models import User


class Perfil(models.Model):

    TIPOS_USUARIO = [
        ('PACIENTE', 'Paciente'),
        ('FAMILIAR', 'Familiar'),
        ('PROFISSIONAL', 'Profissional de Saúde'),
        ('ADMINISTRADOR', 'Administrador'),
    ]

    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='perfil'
    )

    nome_completo = models.CharField(max_length=150)

    cpf = models.CharField(
        max_length=14,
        blank=True
    )

    tipo = models.CharField(
        max_length=20,
        choices=TIPOS_USUARIO,
        default='PACIENTE'
    )

    telefone = models.CharField(max_length=20, blank=True)

    data_nascimento = models.DateField(
        null=True,
        blank=True
    )

    endereco = models.CharField(max_length=200, blank=True)

    cidade = models.CharField(max_length=100, blank=True)

    estado = models.CharField(max_length=2, blank=True)

    criado_em = models.DateTimeField(auto_now_add=True)

    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.nome_completo} - {self.get_tipo_display()}'

# Create your models here.
