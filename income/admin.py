from django.contrib import admin
from .models import Income

@admin.register(Income)
class IncomeAdmin(admin.ModelAdmin):
    list_display = ("project", "owner", "amount", "date", "created_at")
    list_filter = ("owner", "project", "date")
    search_fields = ("description",)
