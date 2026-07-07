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


class RecentActivityView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        activities = []

        # PROJECT CREATED
        for p in Project.objects.filter(owner=user).order_by('-created_at')[:5]:
            activities.append({
                "type": "project_created",
                "title": p.title,
                "description": "New project created",
                "timestamp": p.created_at,
            })

        # PROJECT UPDATED
        for p in Project.objects.filter(owner=user).order_by('-updated_at')[:5]:
            if p.updated_at != p.created_at:
                activities.append({
                    "type": "project_updated",
                    "title": p.title,
                    "description": "Project updated",
                    "timestamp": p.updated_at,
                })

        # PROJECT ARCHIVED
        for p in Project.objects.filter(owner=user, is_archived=True).order_by('-updated_at')[:5]:
            activities.append({
                "type": "project_archived",
                "title": p.title,
                "description": "Project archived",
                "timestamp": p.updated_at,
            })

        # TASK CREATED
        for t in Task.objects.filter(owner=user).order_by('-created_at')[:5]:
            activities.append({
                "type": "task_created",
                "title": t.title,
                "description": "Task created",
                "timestamp": t.created_at,
            })

        # TASK COMPLETED
        for t in Task.objects.filter(owner=user, is_completed=True).order_by('-updated_at')[:5]:
            activities.append({
                "type": "task_completed",
                "title": t.title,
                "description": "Task completed",
                "timestamp": t.updated_at,
            })

        # TIMER HISTORY
        for entry in TimerEntry.objects.filter(owner=user).order_by('-start_time')[:5]:

            # calculate duration
            if entry.end_time:
                diff = entry.end_time - entry.start_time
                minutes = int(diff.total_seconds() // 60)
            else:
                minutes = 0

            activities.append({
                "type": "timer_entry",
                "title": entry.project.title,
                "description": f"Worked for {minutes} minutes",
                "timestamp": entry.start_time,
            })

        # NOTES UPDATED
        for n in Note.objects.filter(owner=user).order_by('-updated_at')[:5]:
            activities.append({
                "type": "note_updated",
                "title": getattr(n, "title", str(n)),  # fallback
                "description": "Note updated",
                "timestamp": n.updated_at,
            })

        # INCOME ADDED
        for inc in Income.objects.filter(owner=user).order_by('-created_at')[:5]:
            activities.append({
                "type": "income_added",
                "title": inc.project.title,
                "description": f"Added income: {inc.amount}",
                "timestamp": inc.created_at,
            })

        # SORT ALL ACTIVITIES BY TIME
        activities.sort(key=lambda x: x["timestamp"], reverse=True)

        # LIMIT TO LAST 10
        return Response(activities[:10])
