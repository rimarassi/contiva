"""Orquestra a geração e a persistência das análises financeiras."""

import calendar
import logging

from django.conf import settings
from django.utils import timezone

from ai.agents.finance_insight_agent import (
    ensure_agent_configured,
    run_finance_agent,
)
from ai.models import AIAnalysis, AnalysisStatus
from users.models import User

logger = logging.getLogger(__name__)


def _default_period():
    today = timezone.localdate()
    period_start = today.replace(day=1)
    last_day = calendar.monthrange(period_start.year, period_start.month)[1]
    return period_start, period_start.replace(day=last_day)


def generate_analysis_for_user(user, period_start=None, period_end=None):
    """Gera uma análise para o usuário e devolve o registro criado."""
    ensure_agent_configured()
    default_start, default_end = _default_period()
    period_start = period_start or default_start
    period_end = period_end or default_end

    analysis = AIAnalysis.objects.create(
        user=user,
        status=AnalysisStatus.PENDING,
        period_start=period_start,
        period_end=period_end,
        model_name=settings.AI_MODEL_NAME,
    )

    try:
        content = run_finance_agent(user, period_start, period_end)
        if not content:
            raise ValueError('O agente não retornou conteúdo para a análise.')
    except Exception as error:
        analysis.status = AnalysisStatus.FAILED
        analysis.error_message = str(error)
        analysis.save(update_fields=['status', 'error_message', 'updated_at'])
        logger.exception(
            'Falha ao gerar análise financeira para %s',
            user.email,
        )
        return analysis

    analysis.content = content
    analysis.status = AnalysisStatus.COMPLETED
    analysis.save(update_fields=['content', 'status', 'updated_at'])
    return analysis


def generate_analyses_for_all_users():
    """Gera análises para todos os usuários ativos com transações."""
    users = User.objects.filter(
        is_active=True,
        transactions__isnull=False,
    ).distinct()
    return [generate_analysis_for_user(user) for user in users]
