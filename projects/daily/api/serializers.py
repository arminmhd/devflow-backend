from rest_framework import serializers
from projects.tasks.models import Task


class DailyTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "project",
            "is_completed",
            "due_date",
            "created_at",
            "updated_at",
        ]
