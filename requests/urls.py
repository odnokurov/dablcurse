from django.urls import path
from . import views
from . import views_admin

app_name = 'requests'

urlpatterns = [
    path('create/', views.create_request_view, name='create_request'),
    path('<int:pk>/', views.request_detail_view, name='request_detail'),
    path('<int:pk>/delete/', views.delete_request_view, name='delete_request'),

    path('admin/dashboard/', views_admin.admin_dashboard, name='admin_dashboard'),
    path('admin/requests/', views_admin.admin_requests_list, name='admin_requests_list'),
    path('admin/requests/<int:pk>/', views_admin.admin_request_detail, name='admin_request_detail'),
    path('admin/requests/<int:pk>/change-status/', views_admin.change_request_status, name='change_request_status'),
    path('admin/categories/', views_admin.manage_categories, name='manage_categories'),
    path('admin/categories/add/', views_admin.add_category, name='add_category'),
    path('admin/categories/<int:pk>/edit/', views_admin.edit_category, name='edit_category'),
    path('admin/categories/<int:pk>/delete/', views_admin.delete_category, name='delete_category'),
]