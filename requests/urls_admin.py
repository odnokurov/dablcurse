from django.urls import path
from . import views_admin

app_name = 'requests_admin'

urlpatterns = [
    path('dashboard/', views_admin.admin_dashboard, name='admin_dashboard'),
    path('requests/', views_admin.admin_requests_list, name='admin_requests_list'),
    path('requests/<int:pk>/', views_admin.admin_request_detail, name='admin_request_detail'),
    path('requests/<int:pk>/change-status/', views_admin.change_request_status, name='change_request_status'),
    path('categories/', views_admin.manage_categories, name='manage_categories'),
    path('categories/add/', views_admin.add_category, name='add_category'),
    path('categories/<int:pk>/edit/', views_admin.edit_category, name='edit_category'),
    path('categories/<int:pk>/delete/', views_admin.delete_category, name='delete_category'),
]