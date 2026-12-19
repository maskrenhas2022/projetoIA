from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('sinais-vitais/registrar/', views.registrar_sinais, name='registrar_sinais'),
    path('sinais-vitais/historico/', views.historico_sinais, name='historico_sinais'),
]
