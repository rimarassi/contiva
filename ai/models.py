from django.conf import settings
from django.db import models


class AnalysisStatus(models.TextChoices):
    PENDING = 'pending', 'Pendente'
    COMPLETED = 'completed', 'Concluída'
    FAILED = 'failed', 'Falhou'


class AIAnalysis(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='ai_analyses',
        verbose_name='usuário',
    )
    status = models.CharField(
        'status',
        max_length=20,
        choices=AnalysisStatus.choices,
        default=AnalysisStatus.PENDING,
    )
    period_start = models.DateField('início do período')
    period_end = models.DateField('fim do período')
    content = models.TextField('conteúdo', blank=True)
    model_name = models.CharField(
        'modelo',
        max_length=100,
        default='openai/gpt-oss-120b',
    )
    error_message = models.TextField('mensagem de erro', blank=True)
    created_at = models.DateTimeField('criado em', auto_now_add=True)
    updated_at = models.DateTimeField('atualizado em', auto_now=True)

    class Meta:
        ordering = ['-created_at']
        get_latest_by = 'created_at'
        verbose_name = 'análise de IA'
        verbose_name_plural = 'análises de IA'

    def __str__(self):
        return f'{self.user.email} - {self.created_at:%d/%m/%Y %H:%M}'
