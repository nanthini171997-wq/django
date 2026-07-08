from rest_framework import serializers
from .models import usersdatas

class userSerializer(serializers.ModelSerializer):
    class Meta:
        model=usersdatas
        fields="__all__"
        