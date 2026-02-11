from django.conf import settings
from django.db import models
from django.utils import timezone


class Pledge(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='pledges'
    )
    title = models.CharField(max_length=120)
    promise = models.TextField(max_length=2000)
    target_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['target_date', '-created_at']

    def is_unlocked(self):
        return self.target_date <= timezone.localdate()

    def __str__(self):
        return f'{self.title} ({self.target_date})'

# Create your models here.
