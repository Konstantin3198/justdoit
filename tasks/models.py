from django.db import models
from users.models import User
# Create your models here.

class Categories(models.TextChoices):
    PERSONAL='personal'
    HOME='home'
    WORK='work'

class Task(models.Model):

    id=models.BigAutoField(primary_key=True,editable=False)
    description=models.CharField(max_length=500)
    starts_at=models.DateTimeField(null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    edited_at=models.DateTimeField(auto_now=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    category=models.CharField(max_length=8,choices=Categories.choices)
    is_important=models.BooleanField(default=False)
    is_completed=models.BooleanField(default=False)

    class Meta:
        constraints=[
            models.CheckConstraint(
                condition=models.Q(category__in=Categories.values),
                name="valid_category"
            )
        ]
    
