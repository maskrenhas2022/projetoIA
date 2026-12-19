from django.db import models
from django.contrib.auth.models import User
from accounts.models import Perfil


class SinalVital(models.Model):

    paciente = models.ForeignKey(
        Perfil,
        on_delete=models.CASCADE,
        related_name='sinais_vitais'
    )

    registrado_por = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='registros_sinais_vitais'
    )

    data_registro = models.DateTimeField(auto_now_add=True)

    pressao_sistolica = models.PositiveSmallIntegerField(
        null=True, blank=True
    )

    pressao_diastolica = models.PositiveSmallIntegerField(
        null=True, blank=True
    )

    frequencia_cardiaca = models.PositiveSmallIntegerField(
        null=True, blank=True
    )

    glicemia = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=True,
        blank=True
    )

    peso = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )

    temperatura = models.DecimalField(
        max_digits=4,
        decimal_places=1,
        null=True,
        blank=True
    )

    saturacao = models.PositiveSmallIntegerField(
        null=True,
        blank=True
    )

    observacoes = models.TextField(blank=True)

    class Meta:
        ordering = ['-data_registro']
        verbose_name = 'Sinal vital'
        verbose_name_plural = 'Sinais vitais'

    def __str__(self):
        return f'Sinais vitais de {self.paciente.nome_completo}'
