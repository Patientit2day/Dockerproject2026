from rest_framework import serializers
from .models import Terroriste

class TerroristeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Terroriste
        fields = '__all__'  # ou liste tous les champs si tu veux