from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    TYPE_CHOICES = (
        ('buyer', 'Покупатель'),
        ('shop', 'Магазин'),
    )
    email = models.EmailField("email", unique=True)
    type = models.CharField("Тип пользователя", max_length=10, choices=TYPE_CHOICES, default='buyer')
    company = models.CharField("Компания", max_length=100, blank=True)
    position = models.CharField("Должность", max_length=100, blank=True)
    phone = models.CharField("Телефон", max_length=20, blank=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self) -> str:
        return self.email
