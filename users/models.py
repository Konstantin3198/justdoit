from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
import uuid
# Create your models here.

class CustomManager(BaseUserManager):
    def create_user(self, email, username, password=None, **extra_fields)->User:
        if not email:
            raise ValueError("Users must have an email address")
        email = self.normalize_email(email)
        user = self.model(email=email, username=username, **extra_fields)
        user.set_password(password)  # Hashes the password properly
        user.save(using=self._db)
        return user


class User(AbstractBaseUser):
    id=models.UUIDField(primary_key=True,default=uuid.uuid7,editable=False)
    username=models.CharField(max_length=100,unique=False)
    email=models.CharField(max_length=254,unique=False)
    password=models.CharField(max_length=150)
    user_img=models.ImageField(upload_to='profile_images',blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    edited_at=models.DateTimeField(auto_now=True)

    objects=CustomManager()
    REQUIRED_FIELDS=['username']
    USERNAME_FIELD='email'
    last_login=None

    class Meta: 
        constraints=[
            models.UniqueConstraint(
                fields=['username'],name='unique_username'
            ),
            models.UniqueConstraint(
                fields=['email'],name='unique_email'
            )
        ]

