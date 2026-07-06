from django.db import models
from django.conf import settings
from projects.models import Project
from projects.tasks.models import Task


class Note(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notes")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="notes")
    task = models.ForeignKey(Task, on_delete=models.SET_NULL, null=True, blank=True, related_name="notes")

    title = models.CharField(max_length=255)
    content = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
