"""
Authentication serializers
"""
from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class LoginSerializer(serializers.Serializer):
    """Serializer untuk login dengan username dan password"""
    username = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})

    def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            raise serializers.ValidationError("Username dan password harus diisi")

        return data


class TokenSerializer(serializers.ModelSerializer):
    """Serializer untuk Token"""
    user = UserSerializer(read_only=True)

    class Meta:
        model = Token
        fields = ['key', 'user']
        read_only_fields = ['key']
