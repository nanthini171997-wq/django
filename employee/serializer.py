from rest_framework import serializers
from .models import empdata

class empSerializer(serializers.ModelSerializer):
    class Meta:
        model=empdata
        fields='__all__'
        