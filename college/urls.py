"""
URL configuration for college project.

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
from django.urls import path, include
from cms import views

app_name = 'cms'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('markentry/', views.showmarkentry, name='markentry'),
    path('showmark/', views.showmark, name='showmark'),
    path('showmarkdetails/<int:rno>/', views.showmarkdetail, name='showmarkdetails'),
   path('editstudent/<str:msg>/', views.editstudent, name='editstudent'),
   path('editstudentdetail/<int:rno>/',views.editstudentdetail, name='editstudentdetail'),

]
