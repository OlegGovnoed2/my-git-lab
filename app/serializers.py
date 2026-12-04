from rest_framework import serializers
from .models import Item
class ItemV1Serializer(serializers.ModelSerializer):
    class Meta:
        model=Item
        fields=['id','name','description']
        read_only_fields=['id']
class ItemV2Serializer(serializers.ModelSerializer):
    class Meta:
        model=Item
        fields=['id','name','description','category']
        read_only_fields=['id']
