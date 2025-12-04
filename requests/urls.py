from django.urls import path
from . import views

app_name = 'requests'

urlpatterns = [
    path('create/', views.create_request_view, name='create_request'),
    path('<int:pk>/', views.request_detail_view, name='request_detail'),
    path('<int:pk>/delete/', views.delete_request_view, name='delete_request'),
]