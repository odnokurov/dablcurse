from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from main.views import home

from django.contrib.admin.sites import AdminSite

class SuperAdminSite(AdminSite):
    site_header = "Design.pro - Суперадминистратор"
    site_title = "Суперадмин-панель"
    index_title = "Расширенное управление"

superadmin_site = SuperAdminSite(name='superadmin')

from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin, GroupAdmin

superadmin_site.register(User, UserAdmin)
superadmin_site.register(Group, GroupAdmin)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('superadmin/', superadmin_site.urls),
    path('', home, name='home'),
    path('users/', include('users.urls')),
    path('requests/', include('requests.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)