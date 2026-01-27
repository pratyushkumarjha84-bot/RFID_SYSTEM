from django.urls import path
from .views import add_rfid, delete_rfid, validate_rfid, admin_panel, list_rfids, home, user_login, admin_login

urlpatterns = [
    path("", home, name="home"),
    path('add-rfid/', add_rfid, name='add_rfid'),
    path('delete-rfid/<str:rfid>/', delete_rfid, name='delete_rfid'),
    path('validate-rfid/<str:rfid>/', validate_rfid, name='validate_rfid'),
    path('admin-panel/', admin_panel, name='admin_panel'),
    path('list-rfids/', list_rfids, name='list_rfids'),
    path('admin-login/', admin_login, name='admin_login'),
    path('user-login/', user_login, name='user_login'),
]



