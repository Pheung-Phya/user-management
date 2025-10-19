from django.shortcuts import redirect
from django.urls import path
from django.utils.http import parse_http_date

from . import views

urlpatterns = [
    path('', lambda request: redirect('login')),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
]