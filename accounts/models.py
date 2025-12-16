from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    Role_Choices = [
        ('admin', 'Admin'),
        ('patient', 'Patient'),
        ('lab_staff', 'Lab Staff')
    ]
    role = models.CharField(max_length=20, choices=Role_Choices)

    def __str__(self):
        return f"{self.username} ({self.role})"
