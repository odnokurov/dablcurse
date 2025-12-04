import os
import sys
import django


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'designportal.settings')

try:
    django.setup()
except Exception as e:
    print(f"Ошибка при настройке Django: {e}")
    print(f"Текущий путь: {BASE_DIR}")
    print(f"Настройки: designportal.settings")
    sys.exit(1)

from requests.models import Category


def create_initial_categories():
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
            print(f'Создана категория: {category_name}')
            created_count += 1
        else:
            print(f'Категория уже существует: {category_name}')

    return created_count


if __name__ == '__main__':
    print("Создание начальных данных для Design.pro...")
    print("-" * 50)

    try:
        count = create_initial_categories()
        print("-" * 50)
        print(f"Готово! Создано/обновлено категорий: {count}")

        print("\nТекущие категории в базе данных:")
        for cat in Category.objects.all():
            print(f"  • {cat.name}")

    except Exception as e:
        print(f"Ошибка: {e}")
        print("\nВозможные причины:")
        print("1. Не выполнены миграции (python manage.py migrate)")
        print("2. Нет таблицы Category в БД")
        print("3. Проблемы с подключением к БД")