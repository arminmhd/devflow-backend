from rest_framework import serializers
from ..models import Note


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = [
            "id",
            "project",
            "task",
            "title",
            "content",
            "created_at",
            "updated_at",
        ]


class NoteCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ["project", "task", "title", "content"]
