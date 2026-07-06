from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from ..models import Income
from .serializers import IncomeSerializer, IncomeCreateSerializer


class IncomeListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Income.objects.filter(owner=self.request.user)

    def get_serializer_class(self):
        if self.request.method == "POST":
            return IncomeCreateSerializer
        return IncomeSerializer

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class IncomeDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = IncomeSerializer

    def get_queryset(self):
        return Income.objects.filter(owner=self.request.user)
