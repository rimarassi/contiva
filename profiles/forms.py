from django import forms

from core.mixins import StyledFormMixin
from profiles.models import Profile


class ProfileForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('full_name', 'phone')
        labels = {
            'full_name': 'Nome completo',
            'phone': 'Telefone',
        }
