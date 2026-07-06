from rest_framework import serializers
from ..models import TimerEntry


class TimerEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = TimerEntry
        fields = [
            "id",
            "project",
            "task",
            "start_time",
            "end_time",
            "created_at",
        ]


class TimerStartSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimerEntry
        fields = ["project", "task", "start_time"]


class TimerStopSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimerEntry
        fields = ["end_time"]
