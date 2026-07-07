from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "is_archived", "created_at", "updated_at")
    list_filter = ("is_archived", "owner")
    search_fields = ("title", "description")
