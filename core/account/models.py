from django.db import models
from django.contrib.auth.models import AbstractUser
from .manager import UserManager   # ✅ import custom manager


class CustomUserModel(AbstractUser):
    username = None  # remove username field
    phone_number = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True, null=True, blank=True)  # allow blank/null
    user_bio = models.CharField(max_length=100, blank=True, null=True)
    profile_image = models.ImageField(upload_to="profile", blank=True, null=True)

    USERNAME_FIELD = "phone_number"
    REQUIRED_FIELDS = ["email"]  # so createsuperuser asks for email

    objects = UserManager()  # ✅ attach custom manager
