from datetime import date
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db import models  


from projects.models import Project
from projects.tasks.models import Task
from projects.timer.models import TimerEntry
from projects.income.models import Income
from projects.notes.models import Note


class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        today = date.today()

        # Projects
        projects_count = Project.objects.filter(owner=user).count()

        # Tasks
        tasks_count = Task.objects.filter(owner=user).count()
        completed_tasks = Task.objects.filter(owner=user, is_completed=True).count()
        today_tasks = Task.objects.filter(owner=user, due_date=today).count()

        # Timer (today)
        today_entries = TimerEntry.objects.filter(owner=user, start_time__date=today)
        total_minutes_today = 0
        for entry in today_entries:
            if entry.end_time:
                diff = entry.end_time - entry.start_time
                total_minutes_today += int(diff.total_seconds() // 60)

        # Income (this month)
        month_income = Income.objects.filter(
            owner=user,
            date__year=today.year,
            date__month=today.month
        ).aggregate(total=models.Sum("amount"))["total"] or 0

        # Notes
        notes_count = Note.objects.filter(owner=user).count()

        data = {
            "projects_count": projects_count,
            "tasks_count": tasks_count,
            "completed_tasks": completed_tasks,
            "today_tasks": today_tasks,
            "time_today_minutes": total_minutes_today,
            "income_this_month": float(month_income),
            "notes_count": notes_count,
        }

        return Response(data)
