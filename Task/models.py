from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Tasks(models.Model):
    user=models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )
    title=models.CharField(null=False)
    desc=models.CharField(max_length=300)
    created_at=models.DateField()
    due_date=models.DateField(null=False)
    is_completed=models.BooleanField(default=False)

    def __str__(self):
        return self.title
