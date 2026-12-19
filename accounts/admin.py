from django.contrib import admin
from .models import Perfil


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):

    list_display = (
        'usuario',
        'tipo',
        'telefone',
        'data_nascimento',
        'criado_em',
    )

    list_filter = (
        'tipo',
        'criado_em',
    )

    search_fields = (
        'usuario__username',
        'usuario__first_name',
        'usuario__last_name',
        'telefone',
    )

    ordering = ('usuario__username',)

# Register your models here.
