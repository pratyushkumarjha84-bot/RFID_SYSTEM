from django.contrib import admin
from django.urls import path
from test_app import views

urlpatterns = [
    path('', views.scan_page, name='scan_page'),
    path('log-scan/', views.log_scan, name='log_scan'),
    path('get-last-scan/', views.get_last_scan, name='get_last_scan'),
]