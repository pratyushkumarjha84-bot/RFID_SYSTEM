from django.db import models
from django.contrib.auth.models import AbstractUser

class RFIDTag(models.Model):
    rfid = models.CharField(max_length=20, unique=True)
    added_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.rfid

class CustomUser(AbstractUser):
    is_admin = models.BooleanField(default=False)
    rfid_tag = models.CharField(max_length=50, unique=True, null=True, blank=True)

    def __str__(self):
        return self.username

class UserProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name