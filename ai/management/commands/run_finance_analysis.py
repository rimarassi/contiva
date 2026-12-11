from django.core.exceptions import ImproperlyConfigured
from django.core.management.base import BaseCommand, CommandError

from ai.agents.finance_insight_agent import ensure_agent_configured
from ai.models import AnalysisStatus
from ai.services.analysis_service import (
    generate_analyses_for_all_users,
    generate_analysis_for_user,
)
from users.models import User


class Command(BaseCommand):
    help = 'Gera análises financeiras com IA para os usuários do Contiva.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--user',
            dest='email',
            help='Email do usuário que terá a análise gerada.',
        )

    def handle(self, *args, **options):
        try:
            ensure_agent_configured()
        except ImproperlyConfigured as error:
            raise CommandError(str(error)) from error

        email = options['email']
        if email:
            try:
                user = User.objects.get(email=email)
            except User.DoesNotExist as error:
                raise CommandError(
                    f'Usuário com email {email} não encontrado.'
                ) from error
            analyses = [generate_analysis_for_user(user)]
        else:
            analyses = generate_analyses_for_all_users()

        completed = [
            analysis for analysis in analyses
            if analysis.status == AnalysisStatus.COMPLETED
        ]
        failed = [
            analysis for analysis in analyses
            if analysis.status == AnalysisStatus.FAILED
        ]

        self.stdout.write(f'Usuários analisados: {len(analyses)}')
        self.stdout.write(f'Concluídas: {len(completed)}')
        self.stdout.write(f'Falhas: {len(failed)}')
        for analysis in analyses:
            self.stdout.write(
                f'- {analysis.user.email}: análise #{analysis.pk} '
                f'{analysis.get_status_display().lower()}'
            )
