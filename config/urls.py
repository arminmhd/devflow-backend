"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path , include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/accounts/", include("accounts.api.urls")),
    path("api/projects/", include("projects.api.urls")),
    path("api/tasks/", include("projects.tasks.api.urls")),
    path("api/daily/", include("projects.daily.api.urls")),
    path("api/timer/", include("projects.timer.api.urls")),
    path("api/income/", include("projects.income.api.urls")),
    path("api/notes/", include("projects.notes.api.urls")),
    path("api/dashboard/", include("projects.dashboard.api.urls")),
]
