from django.contrib import admin
from .models import Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "project", "task", "created_at", "updated_at")
    list_filter = ("owner", "project")
    search_fields = ("title", "content")
