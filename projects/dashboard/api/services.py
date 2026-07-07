from projects.models import Project
from tasks.models import Task
from timer.models import TimerHistory
from notes.models import Note
from income.models import Income


class RecentActivityService:
    def get_recent_activity(self, user):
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
        for t in Task.objects.filter(owner=user, is_completed=True).order_by('-completed_at')[:5]:
            activities.append({
                "type": "task_completed",
                "title": t.title,
                "description": "Task completed",
                "timestamp": t.completed_at,
            })

        # TIMER HISTORY
        for th in TimerHistory.objects.filter(owner=user).order_by('-start_time')[:5]:
            activities.append({
                "type": "timer_started",
                "title": th.task.title if th.task else "Timer",
                "description": f"Worked for {th.duration_minutes} minutes",
                "timestamp": th.start_time,
            })

        # NOTES UPDATED
        for n in Note.objects.filter(owner=user).order_by('-updated_at')[:5]:
            activities.append({
                "type": "note_updated",
                "title": n.title,
                "description": "Note updated",
                "timestamp": n.updated_at,
            })

        # INCOME ADDED
        for inc in Income.objects.filter(owner=user).order_by('-created_at')[:5]:
            activities.append({
                "type": "income_added",
                "title": inc.title,
                "description": f"Added income: {inc.amount}",
                "timestamp": inc.created_at,
            })

        # SORT ALL ACTIVITIES BY TIME
        activities.sort(key=lambda x: x["timestamp"], reverse=True)

        # LIMIT TO LAST 10
        return activities[:10]
