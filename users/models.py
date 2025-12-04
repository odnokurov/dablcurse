from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import RegexValidator


class CustomUser(AbstractUser):
    username = models.CharField(
        max_length=50,
        unique=True,
        validators=[
            RegexValidator(
                regex='^[a-zA-Z-]+$',
                message='Логин может содержать только латинские буквы и дефис'
            )
        ],
        verbose_name='Логин'
    )

    full_name = models.CharField(
        max_length=100,
        validators=[
            RegexValidator(
                regex='^[А-Яа-яЁё\s-]+$',
                message='ФИО может содержать только кириллические буквы, пробелы и дефис'
            )
        ],
        verbose_name='ФИО'
    )
    is_admin = models.BooleanField(default=False, verbose_name='Администратор')

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.full_name

    def has_admin_permission(self):
        return self.is_admin or self.is_superuser

    email = models.EmailField(unique=True, verbose_name='Email')
    is_admin = models.BooleanField(default=False, verbose_name='Администратор')

    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', 'full_name']

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.full_name