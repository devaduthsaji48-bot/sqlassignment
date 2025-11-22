from rest_framework import serializers
from accounts.models import Profile
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    """Basic user serializer for linking with Profile."""
    
    class Meta:
        model = User
        fields = ["id", "username", "email"]


class ProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for Profile with nested User.
    """
    user = UserSerializer()

    class Meta:
        model = Profile
        fields = [
            "uuid",
            "user",
            "full_name",
            "role",
            "created_at",
            "modified_at",
        ]

    def create(self, validated_data):
        user_data = validated_data.pop("user")
        user = User.objects.create(**user_data)
        return Profile.objects.create(user=user, **validated_data)
