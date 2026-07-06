from django.db import models
from django.conf import settings
from projects.models import Project
from projects.tasks.models import Task


class TimerEntry(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="timer_entries")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="timer_entries")
    task = models.ForeignKey(Task, on_delete=models.SET_NULL, null=True, blank=True, related_name="timer_entries")

    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.owner} - {self.project} - {self.start_time}"
