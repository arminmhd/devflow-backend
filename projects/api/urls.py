from django.urls import path
from .views import (
    ProjectListCreateView,
    ProjectDetailView,
    ProjectStatsView,
)

urlpatterns = [
    path("", ProjectListCreateView.as_view(), name="projects"),
    path("<int:pk>/", ProjectDetailView.as_view(), name="project_detail"),
    path("<int:pk>/stats/", ProjectStatsView.as_view(), name="project_stats"),
]
