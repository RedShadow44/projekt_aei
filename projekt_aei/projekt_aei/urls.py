"""
URL configuration for projekt_aei project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', views.homepage),
    # path('texts/', views.texts),
    # path('freq_list/', views.freq_list),
    # path('sem_roles/', views.sem_roles)
    path('', views.homepage, name='home'),
    path('texts/', views.texts, name='texts'),
    path('freq_list/', views.freq_list, name='freq_list'),
    path('sem_roles/', views.sem_roles, name='sem_roles'),

]
