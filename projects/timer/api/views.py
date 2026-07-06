from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from ..models import TimerEntry
from .serializers import TimerEntrySerializer, TimerStartSerializer, TimerStopSerializer


class StartTimerView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = TimerStartSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response({"message": "Timer started"}, status=201)
        return Response(serializer.errors, status=400)


class StopTimerView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            entry = TimerEntry.objects.get(pk=pk, owner=request.user, end_time__isnull=True)
        except TimerEntry.DoesNotExist:
            return Response({"error": "Active timer not found"}, status=404)

        serializer = TimerStopSerializer(entry, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Timer stopped"})
        return Response(serializer.errors, status=400)


class TimerHistoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        entries = TimerEntry.objects.filter(owner=request.user).order_by("-created_at")
        return Response(TimerEntrySerializer(entries, many=True).data)
