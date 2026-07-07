from django.db import models
from django.conf import settings
from projects.models import Project


class Income(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="incomes")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="incomes")

    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)

    date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.project.title} - {self.amount}"
