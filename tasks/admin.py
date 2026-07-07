from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "project", "is_completed", "due_date", "created_at")
    list_filter = ("is_completed", "owner", "project")
    search_fields = ("title", "description")
