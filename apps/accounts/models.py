from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    register_number = models.CharField(max_length=20, unique=True, blank=True, null=True)

    class Meta:
        db_table = "auth_user"

    def __str__(self):
        return self.email or self.username
