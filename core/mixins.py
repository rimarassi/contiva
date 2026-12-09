from django import forms


INPUT_CLASSES = (
    'w-full rounded-lg border border-slate-700 bg-slate-800 px-3 py-2 '
    'text-slate-100 placeholder-slate-500 focus:border-violet-500 '
    'focus:outline-none focus:ring-2 focus:ring-violet-500/40'
)

SELECT_CLASSES = f'{INPUT_CLASSES} pr-10'

TEXTAREA_CLASSES = f'{INPUT_CLASSES} min-h-24'

CHECKBOX_CLASSES = (
    'h-4 w-4 rounded border-slate-600 bg-slate-800 text-violet-500 '
    'focus:ring-2 focus:ring-violet-500/40'
)

FILE_CLASSES = (
    'block w-full text-sm text-slate-300 file:mr-4 file:rounded-lg '
    'file:border-0 file:bg-slate-700 file:px-4 file:py-2 file:text-sm '
    'file:font-semibold file:text-slate-100 hover:file:bg-slate-600'
)

TEXT_INPUTS = (
    forms.TextInput,
    forms.NumberInput,
    forms.EmailInput,
    forms.URLInput,
    forms.SearchInput,
    forms.TelInput,
    forms.PasswordInput,
    forms.DateInput,
    forms.DateTimeInput,
    forms.TimeInput,
)


def merge_class_names(*class_names):
    """Combine class strings, keeping the first occurrence of each class."""
    merged = []
    for value in class_names:
        for name in value.split():
            if name not in merged:
                merged.append(name)
    return ' '.join(merged)


class StyledFormMixin:
    """Apply the design system widget classes to every form field."""

    widget_classes = (
        (forms.CheckboxInput, CHECKBOX_CLASSES),
        (forms.FileInput, FILE_CLASSES),
        (forms.Select, SELECT_CLASSES),
        (forms.Textarea, TEXTAREA_CLASSES),
        (TEXT_INPUTS, INPUT_CLASSES),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            widget = field.widget
            auto_id = self[name].auto_id
            if field.help_text and auto_id:
                widget.attrs.setdefault(
                    'aria-describedby', f'{auto_id}_helptext'
                )
            classes = self.get_widget_classes(widget)
            if not classes:
                continue
            existing = widget.attrs.get('class', '')
            widget.attrs['class'] = merge_class_names(existing, classes)

    @classmethod
    def get_widget_classes(cls, widget):
        for widget_types, classes in cls.widget_classes:
            if isinstance(widget, widget_types):
                return classes
        return ''


class UserOwnedMixin:
    """Restrict objects to the logged user and set the owner on creation."""

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)

    def form_valid(self, form):
        if hasattr(form, 'instance'):
            form.instance.user = self.request.user
        return super().form_valid(form)
