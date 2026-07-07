from django.urls import path
from .views import DashboardView
from .views import RecentActivityView

urlpatterns = [
    path("", DashboardView.as_view(), name="dashboard"),
    path('recent-activity/', RecentActivityView.as_view()),
]
