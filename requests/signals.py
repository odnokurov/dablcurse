from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.apps import apps


@receiver(post_migrate)
def create_initial_categories(sender, **kwargs):
    if sender.name == 'requests':
        Category = apps.get_model('requests', 'Category')

        initial_categories = [
            '3D-дизайн',
            '2D-дизайн',
            'Эскиз',
            'Полный дизайн-проект',
            'Консультация',
        ]

        for category_name in initial_categories:
            Category.objects.get_or_create(name=category_name)

        print(f"Созданы начальные категории для приложения 'requests'")