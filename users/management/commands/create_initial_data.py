from django.core.management.base import BaseCommand
from requests.models import Category


class Command(BaseCommand):
    help = 'Создает начальные данные для проекта Design.pro'

    def handle(self, *args, **options):
        initial_categories = [
            '3D-дизайн',
            '2D-дизайн',
            'Эскиз',
            'Полный дизайн-проект',
            'Консультация',
        ]

        created_count = 0
        for category_name in initial_categories:
            obj, created = Category.objects.get_or_create(name=category_name)
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Создана категория: {category_name}')
                )
                created_count += 1
            else:
                self.stdout.write(
                    self.style.WARNING(f'Категория уже существует: {category_name}')
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'\nГотово! Создано/обновлено категорий: {created_count}'
            )
        )

        self.stdout.write('\nТекущие категории в базе данных:')
        for cat in Category.objects.all():
            self.stdout.write(f'  • {cat.name}')