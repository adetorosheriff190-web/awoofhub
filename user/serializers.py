from rest_framework import serializers 
from user.models import User

class HomeSerializers(serializers.Serializer):
    username = serializers.CharField()
    weight = serializers.IntegerField()
    age = serializers.IntegerField()
    def validate(self, attr):
        username = attr.get("username")
        if len(username) < 10:
            raise serializers.ValidationError("Your username is too short")
        age = attr.get("age")
        if a < 18:
            raise serializers.ValidationError("Age must be 18 and above")
        return attr    

class UserSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [] 
