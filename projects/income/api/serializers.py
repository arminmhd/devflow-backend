from rest_framework import serializers
from ..models import Income


class IncomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Income
        fields = [
            "id",
            "project",
            "amount",
            "description",
            "date",
            "created_at",
        ]


class IncomeCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Income
        fields = ["project", "amount", "description", "date"]
