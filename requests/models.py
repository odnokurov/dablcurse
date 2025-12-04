from django.db import models
from django.conf import settings
from django.utils import timezone
from django.core.validators import FileExtensionValidator, ValidationError
import os


def validate_file_size(value):
    filesize = value.size
    if filesize > 2 * 1024 * 1024:  # 2MB
        raise ValidationError("Максимальный размер файла - 2MB")
    return value


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название категории')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name


class DesignRequest(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'Принято в работу'),
        ('completed', 'Выполнено'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='requests',
        verbose_name='Пользователь'
    )
    title = models.CharField(max_length=200, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name='Категория'
    )
    image = models.ImageField(
        upload_to='requests/images/%Y/%m/%d/',
        verbose_name='Фото помещения/план',
        validators=[
            FileExtensionValidator(['jpg', 'jpeg', 'png', 'bmp']),
            validate_file_size,
        ]
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        verbose_name='Статус'
    )
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    admin_comment = models.TextField(blank=True, verbose_name='Комментарий администратора')
    design_image = models.ImageField(
        upload_to='requests/designs/%Y/%m/%d/',
        blank=True,
        null=True,
        verbose_name='Готовый дизайн',
        validators=[
            FileExtensionValidator(['jpg', 'jpeg', 'png', 'bmp']),
            validate_file_size,
        ]
    )

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def can_be_deleted(self):
        return self.status == 'new'

    def get_status_display_class(self):
        status_classes = {
            'new': 'badge bg-secondary',
            'in_progress': 'badge bg-warning text-dark',
            'completed': 'badge bg-success',
        }
        return status_classes.get(self.status, 'badge bg-secondary')

    def get_status_display_icon(self):
        icons = {
            'new': 'bi-plus-circle',
            'in_progress': 'bi-hourglass-split',
            'completed': 'bi-check-circle',
        }
        return icons.get(self.status, 'bi-question-circle')