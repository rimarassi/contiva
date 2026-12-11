from django.contrib import admin

from ai.models import AIAnalysis


@admin.register(AIAnalysis)
class AIAnalysisAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'status',
        'period_start',
        'period_end',
        'model_name',
        'created_at',
    )
    list_filter = ('status', 'model_name')
    search_fields = ('user__email',)
    readonly_fields = (
        'user',
        'status',
        'period_start',
        'period_end',
        'content',
        'model_name',
        'error_message',
        'created_at',
        'updated_at',
    )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
