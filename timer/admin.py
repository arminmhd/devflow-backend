from django.contrib import admin
from .models import TimerEntry

@admin.register(TimerEntry)
class TimerEntryAdmin(admin.ModelAdmin):
    list_display = ("owner", "project", "task", "start_time", "end_time", "created_at")
    list_filter = ("owner", "project")
    search_fields = ("project__title", "task__title")
