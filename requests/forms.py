from django import forms
from django.core.exceptions import ValidationError
from .models import DesignRequest, Category


class DesignRequestForm(forms.ModelForm):
    class Meta:
        model = DesignRequest
        fields = ['title', 'description', 'category', 'image']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название проекта'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Опишите ваши пожелания к дизайну...'
            }),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'title': 'Название проекта',
            'description': 'Описание',
            'category': 'Категория',
            'image': 'Фото помещения или план',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.all()

    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image:
            allowed_extensions = ['jpg', 'jpeg', 'png', 'bmp']
            ext = image.name.split('.')[-1].lower()
            if ext not in allowed_extensions:
                raise ValidationError(
                    f'Разрешены только файлы с расширениями: {", ".join(allowed_extensions)}'
                )

            if image.size > 2 * 1024 * 1024:  # 2MB
                raise ValidationError('Максимальный размер файла - 2MB')

        return image

class DeleteRequestForm(forms.Form):
    confirm = forms.BooleanField(
        required=True,
        label='Да, я подтверждаю удаление',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )