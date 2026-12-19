from django import forms
from .models import SinalVital


class SinalVitalForm(forms.ModelForm):

    class Meta:
        model = SinalVital

        fields = [
            'pressao_sistolica',
            'pressao_diastolica',
            'frequencia_cardiaca',
            'glicemia',
            'peso',
            'temperatura',
            'saturacao',
            'observacoes',
        ]

        labels = {
            'pressao_sistolica': 'Pressão sistólica (mmHg)',
            'pressao_diastolica': 'Pressão diastólica (mmHg)',
            'frequencia_cardiaca': 'Frequência cardíaca (bpm)',
            'glicemia': 'Glicemia (mg/dL)',
            'peso': 'Peso (kg)',
            'temperatura': 'Temperatura (°C)',
            'saturacao': 'Saturação de oxigênio (%)',
            'observacoes': 'Observações',
        }

        widgets = {
            'observacoes': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Observações adicionais...',
            }),
        }
