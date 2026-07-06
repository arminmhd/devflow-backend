from datetime import date
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from projects.tasks.models import Task
from .serializers import DailyTaskSerializer


class TodayTasksView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = date.today()
        tasks = Task.objects.filter(owner=request.user, due_date=today)
        return Response(DailyTaskSerializer(tasks, many=True).data)


class OverdueTasksView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = date.today()
        tasks = Task.objects.filter(owner=request.user, due_date__lt=today, is_completed=False)
        return Response(DailyTaskSerializer(tasks, many=True).data)


class CompletedTodayTasksView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = date.today()
        tasks = Task.objects.filter(owner=request.user, updated_at__date=today, is_completed=True)
        return Response(DailyTaskSerializer(tasks, many=True).data)
