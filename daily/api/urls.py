from django.urls import path
from .views import TodayTasksView, OverdueTasksView, CompletedTodayTasksView

urlpatterns = [
    path("today/", TodayTasksView.as_view(), name="daily_today"),
    path("overdue/", OverdueTasksView.as_view(), name="daily_overdue"),
    path("completed/", CompletedTodayTasksView.as_view(), name="daily_completed"),
]
