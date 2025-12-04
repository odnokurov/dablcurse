from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistrationForm, LoginForm
from requests.models import DesignRequest
from requests.forms import DesignRequestForm, DeleteRequestForm


def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('profile')
    else:
        form = RegistrationForm()

    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                messages.success(request, 'Вход выполнен успешно!')

                if user.is_admin or user.is_superuser:
                    return redirect('admin:index')
                return redirect('profile')
            else:
                messages.error(request, 'Неверный логин или пароль')
    else:
        form = LoginForm()

    return render(request, 'users/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, 'Вы успешно вышли из системы')
    return redirect('home')


@login_required
def profile_view(request):
    user_requests = DesignRequest.objects.filter(
        user=request.user
    ).select_related('category').order_by('-created_at')

    status_filter = request.GET.get('status', 'all')
    if status_filter != 'all':
        user_requests = user_requests.filter(status=status_filter)

    stats = {
        'total': DesignRequest.objects.filter(user=request.user).count(),
        'new': DesignRequest.objects.filter(user=request.user, status='new').count(),
        'in_progress': DesignRequest.objects.filter(
            user=request.user, status='in_progress'
        ).count(),
        'completed': DesignRequest.objects.filter(
            user=request.user, status='completed'
        ).count(),
    }

    context = {
        'user_requests': user_requests,
        'stats': stats,
        'status_filter': status_filter,
        'status_choices': [
            ('all', 'Все заявки'),
            ('new', 'Новые'),
            ('in_progress', 'В работе'),
            ('completed', 'Выполненные'),
        ]
    }
    return render(request, 'users/profile.html', context)