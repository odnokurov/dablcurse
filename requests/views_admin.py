from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.urls import reverse
from .models import DesignRequest, Category
from .forms import ChangeStatusForm, CategoryForm

def admin_required(view_func):

    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not (request.user.is_admin or request.user.is_superuser):
            messages.error(request, 'У вас нет прав администратора')
            return redirect('home')
        return view_func(request, *args, **kwargs)

    return wrapper


@login_required
@admin_required
def admin_dashboard(request):
    stats = {
        'total': DesignRequest.objects.count(),
        'new': DesignRequest.objects.filter(status='new').count(),
        'in_progress': DesignRequest.objects.filter(status='in_progress').count(),
        'completed': DesignRequest.objects.filter(status='completed').count(),
    }

    recent_requests = DesignRequest.objects.select_related(
        'user', 'category'
    ).order_by('-created_at')[:10]

    context = {
        'stats': stats,
        'recent_requests': recent_requests,
    }
    return render(request, 'requests/admin_dashboard.html', context)

@login_required
@admin_required
def admin_requests_list(request):
    status_filter = request.GET.get('status', 'all')
    category_filter = request.GET.get('category', 'all')

    requests = DesignRequest.objects.select_related(
        'user', 'category'
    ).order_by('-created_at')

    if status_filter != 'all':
        requests = requests.filter(status=status_filter)

    if category_filter != 'all':
        requests = requests.filter(category_id=category_filter)

    categories = Category.objects.all()

    context = {
        'requests': requests,
        'categories': categories,
        'status_filter': status_filter,
        'category_filter': category_filter,
        'status_choices': [
            ('all', 'Все статусы'),
            ('new', 'Новые'),
            ('in_progress', 'В работе'),
            ('completed', 'Выполненные'),
        ]
    }
    return render(request, 'requests/admin_requests_list.html', context)

@login_required
@admin_required
def admin_request_detail(request, pk):
    """Детали заявки для администратора"""
    design_request = get_object_or_404(
        DesignRequest.objects.select_related('user', 'category'),
        pk=pk
    )

    context = {
        'request': design_request,
    }
    return render(request, 'requests/admin_request_detail.html', context)

@login_required
@admin_required
def change_request_status(request, pk):
    design_request = get_object_or_404(DesignRequest, pk=pk)

    if design_request.status in ['in_progress', 'completed']:
        messages.error(
            request,
            f'Нельзя изменить статус заявки, которая уже "{design_request.get_status_display()}"'
        )
        return redirect('admin_request_detail', pk=pk)

    if request.method == 'POST':
        form = ChangeStatusForm(request.POST, request.FILES, instance=design_request)
        if form.is_valid():
            design_request = form.save()

            action = 'принята в работу' if design_request.status == 'in_progress' else 'выполнена'
            messages.success(
                request,
                f'Заявка "{design_request.title}" успешно {action}!'
            )

            return redirect('admin_request_detail', pk=pk)
    else:
        form = ChangeStatusForm(instance=design_request)

    context = {
        'request': design_request,
        'form': form,
    }
    return redirect('requests:admin_request_detail', pk=pk)

@login_required
@admin_required
def manage_categories(request):
    categories = Category.objects.all().order_by('name')

    context = {
        'categories': categories,
    }
    return render(request, 'requests/manage_categories.html', context)


@login_required
@admin_required
def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Категория "{category.name}" успешно создана!')
            return redirect('manage_categories')
    else:
        form = CategoryForm()

    context = {
        'form': form,
        'action': 'Добавить',
    }
    return render(request, 'requests/category_form.html', context)


@login_required
@admin_required
def edit_category(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Категория "{category.name}" успешно обновлена!')
            return redirect('manage_categories')
    else:
        form = CategoryForm(instance=category)

    context = {
        'form': form,
        'category': category,
        'action': 'Редактировать',
    }
    return render(request, 'requests/category_form.html', context)

@login_required
@admin_required
def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    requests_count = DesignRequest.objects.filter(category=category).count()

    if request.method == 'POST':
        confirm = request.POST.get('confirm', '')
        if confirm == 'yes':
            category_name = category.name
            deleted_count, _ = DesignRequest.objects.filter(category=category).delete()
            category.delete()

            messages.success(
                request,
                f'Категория "{category_name}" и {deleted_count} связанных заявок удалены!'
            )
            return redirect('manage_categories')
        else:
            messages.info(request, 'Удаление отменено')
            return redirect('manage_categories')

    context = {
        'category': category,
        'requests_count': requests_count,
    }
    return redirect('requests:manage_categories')