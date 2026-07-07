from django.urls import path
from .views import StartTimerView, StopTimerView, TimerHistoryView

urlpatterns = [
    path("start/", StartTimerView.as_view(), name="timer_start"),
    path("<int:pk>/stop/", StopTimerView.as_view(), name="timer_stop"),
    path("history/", TimerHistoryView.as_view(), name="timer_history"),
]
