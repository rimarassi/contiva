from django import forms

from categories.models import Category, CategoryType
from core.mixins import StyledFormMixin


class CategoryForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Category
        fields = ('name', 'category_type')
        labels = {
            'name': 'Nome da categoria',
            'category_type': 'Tipo',
        }

    def __init__(self, *args, user=None, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)
        self.fields['category_type'].choices = [
            ('', 'Selecione o tipo'),
            *CategoryType.choices,
        ]

    def clean(self):
        cleaned_data = super().clean()
        name = cleaned_data.get('name')
        category_type = cleaned_data.get('category_type')

        if self.user and name and category_type:
            duplicated = Category.objects.filter(
                user=self.user,
                name=name,
                category_type=category_type,
            ).exclude(pk=self.instance.pk)
            if duplicated.exists():
                self.add_error(
                    'name',
                    'Já existe uma categoria com este nome e tipo.',
                )

        return cleaned_data
