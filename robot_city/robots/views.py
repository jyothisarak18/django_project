from django.shortcuts import render
from .models import Robot
from rest_framework import permissions, viewsets
from .serializers import RobotSerializer

class RobotViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to be viewed or edited.
    """
    queryset = Robot.objects.all()
    serializer_class = RobotSerializer
    #permission_classes = [permissions.IsAuthenticated]

    def perform_create(self,serializer):
        if self.request.data.get("is_succeed") ==True:
            serializer.save()
        else:
            raise ValueError("manufacturing failed")

