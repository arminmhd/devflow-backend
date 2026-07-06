from django.urls import path
from .views import (
    TaskListCreateView,
    TaskDetailView,
    TaskCompleteView,
    TaskReopenView,
    TodayTasksView,
)

urlpatterns = [
    path("", TaskListCreateView.as_view(), name="tasks"),
    path("<int:pk>/", TaskDetailView.as_view(), name="task_detail"),
    path("<int:pk>/complete/", TaskCompleteView.as_view(), name="task_complete"),
    path("<int:pk>/reopen/", TaskReopenView.as_view(), name="task_reopen"),
    path("today/", TodayTasksView.as_view(), name="tasks_today"),
]
