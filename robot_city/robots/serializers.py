from .models import Robot
from rest_framework import serializers


class RobotSerializer(serializers.ModelSerializer):
    class Meta:
        model = Robot
        fields = ['id', 'name', 'created_at', 'is_succeed','manufacturer','superiority_rank']

