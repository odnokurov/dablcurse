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


class ChangeStatusForm(forms.ModelForm):

    class Meta:
        model = DesignRequest
        fields = ['status', 'admin_comment', 'design_image']
        widgets = {
            'status': forms.Select(attrs={
                'class': 'form-select',
                'id': 'status-select'
            }),
            'admin_comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Введите комментарий для пользователя...'
            }),
            'design_image': forms.FileInput(attrs={
                'class': 'form-control',
                'id': 'design-image-input'
            }),
        }
        labels = {
            'status': 'Новый статус',
            'admin_comment': 'Комментарий',
            'design_image': 'Готовый дизайн (только для статуса "Выполнено")',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['status'].choices = [
            ('in_progress', 'Принято в работу'),
            ('completed', 'Выполнено'),
        ]

    def clean(self):
        cleaned_data = super().clean()
        status = cleaned_data.get('status')
        admin_comment = cleaned_data.get('admin_comment')
        design_image = cleaned_data.get('design_image')

        if status == 'in_progress' and not admin_comment:
            self.add_error('admin_comment',
                           'Для статуса "Принято в работу" обязателен комментарий')

        if status == 'completed' and not design_image:
            self.add_error('design_image',
                           'Для статуса "Выполнено" обязательно загрузить готовый дизайн')

        if self.instance and self.instance.status in ['in_progress', 'completed']:
            raise ValidationError(
                f'Нельзя изменить статус заявки, которая уже "{self.instance.get_status_display()}"'
            )

        return cleaned_data


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название категории...'
            }),
        }
        labels = {
            'name': 'Название категории',
        }