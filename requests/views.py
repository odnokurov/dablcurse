from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponseForbidden
from .models import DesignRequest, Category
from .forms import DesignRequestForm, DeleteRequestForm

def is_owner_or_admin(user, request_pk):
    if user.is_admin or user.is_superuser:
        return True
    try:
        design_request = DesignRequest.objects.get(pk=request_pk)
        return design_request.user == user
    except DesignRequest.DoesNotExist:
        return False
@login_required
def create_request_view(request):
    if request.method == 'POST':
        form = DesignRequestForm(request.POST, request.FILES)
        if form.is_valid():
            design_request = form.save(commit=False)
            design_request.user = request.user
            design_request.save()

            messages.success(request, 'Заявка успешно создана!')
            return redirect('profile')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = DesignRequestForm()

    categories = Category.objects.all()

    context = {
        'form': form,
        'categories': categories,
    }
    return render(request, 'requests/create_request.html', context)


def request_detail_view(request, pk):
    if not is_owner_or_admin(request.user, pk):
        messages.error(request, 'У вас нет доступа к этой заявке')
        return redirect('profile')

    design_request = get_object_or_404(DesignRequest, pk=pk)

    context = {
        'request': design_request,
    }
    return render(request, 'requests/request_detail.html', context)


def delete_request_view(request, pk):
    design_request = get_object_or_404(DesignRequest, pk=pk)

    if design_request.user != request.user:
        messages.error(request, 'Вы можете удалять только свои заявки')
        return redirect('profile')

    if not design_request.can_be_deleted():
        messages.error(
            request,
            'Нельзя удалить заявку, которая уже принята в работу или выполнена'
        )
        return redirect('request_detail', pk=pk)

    if request.method == 'POST':
        form = DeleteRequestForm(request.POST)
        if form.is_valid() and form.cleaned_data['confirm']:
            title = design_request.title
            design_request.delete()
            messages.success(request, f'Заявка "{title}" успешно удалена!')
            return redirect('profile')
    else:
        form = DeleteRequestForm()

    context = {
        'request': design_request,
        'form': form,
    }
    return render(request, 'requests/delete_request.html', context)