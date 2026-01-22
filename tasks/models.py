from django.db import models


class Task(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(default='')
    slug = models.SlugField(max_length=200)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)
