from django.db import models
from django.utils import timezone


class Post(models.Model):
    content = models.TextField()
    user = models.CharField(max_length=100)
    created_at = models.DateTimeField(default=timezone.now)
    is_flagged = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user}: {self.content[:30]}"


class Flag(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    reason = models.CharField(max_length=255)
    flagged_at = models.DateTimeField(default=timezone.now)
