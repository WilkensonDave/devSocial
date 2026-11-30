from rest_framework import serializers
from .models import User
from django.contrib.auth.password_validation import validate_password

class UserSerializer(serializers.ModelSerializer):
    """User serializer to return required data"""

    class Meta:
        model = User

        fields = [
            "id",
            "email",
            "full_name",
            "username",
            "bio",
            "avatar_url",
            "created_at"
        ]

        read_only_fields = ["id", "created_at"]

class RegisterUserSerializer(serializers.ModelSerializer):
    """serializer to register a user"""
    password = serializers.CharField(write_only=True, required=True)
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = [
            "email",
            "username",
            "full_name",
            "password",
            "password2"
        ]


    def validate(self, attrs):
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError({"password2":"Passwords don't match"})

        temp_user = User(
            email=attrs.get("email"),
            username=attrs.get("username"),
            full_name = attrs.get("full_name", "")
        )

        validate_password(attrs["password"], temp_user)

        return attrs

    def create(self, validated_data):
        """take take the validated data to create the registered user"""
        validated_data.pop("password2")
        user = User.objects.create_user(
            email=validated_data["email"],
            username=validated_data["username"],
            password = validated_data["password"],
            full_name = validated_data.get("full_name", "")
        )
        return user


class LoginSerializer(serializers.Serializer):
    """Validate login credentials. `email` accepts an email or username"""
    email = serializers.CharField(required=True, help_text="Email address or Username")
    password = serializers.CharField(required=True, write_only=True)

class ReactivateSerializer(serializers.Serializer):
    """serializer to reactivate"""
    email = serializers.CharField(required=True, help_text="Email address or Username")
    password = serializers.CharField(required=True, write_only=True)


class ForgetPassword(serializers.Serializer):
    """serializer to handle user forget password"""
    email = serializers.EmailField()

class PasswordResetConfirmSerializer(serializers.Serializer):
    """serializer to confirm password reset link."""
    token = serializers.CharField()
    email = serializers.EmailField()
    new_password = serializers.CharField(write_only=True)


class UpdatePasswordSerializer(serializers.Serializer):
    """Serializer to update a password"""
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)

class LogoutSerializer(serializers.Serializer):
    """Serialzier for user to logout"""
    refresh = serializers.CharField()

class OnlineStatusSerializer(serializers.Serializer):
    """serializer to check if a user is online"""
    is_online = serializers.BooleanField(default=True)

class AccountSuspensionSerializer(serializers.Serializer):
    """serializer for account suspended"""
    is_suspended = serializers.BooleanField(default=False, required=True)

class ProfilePhotoSerializer(serializers.Serializer):
    """serialzier for user to update a profile picture"""
    profile_picture = serializers.ImageField()

class UpdateProfileSerializer(serializers.Serializer):
    """Serialiser for upddating a userprofile"""
    username = serializers.CharField(require=False)
    email = serializers.EmailField(required=False)
    bio = serializers.CharField(required=False)
    profile_picture = serializers.ImageField(required=False)


class MessageSerializer(serializers.Serializer):
    """serializer for response message"""
    message = serializers.CharField()

class ErrorSerializer(serializers.Serializer):
    """serializer for error message"""
    error = serializers.CharField()

class RegisterResponseSerializer(serializers.Serializer):
    """Serializer to provide a response for registering a User"""
    user = UserSerializer()
    access = serializers.CharField()
    refresh = serializers.CharField()
    message = serializers.CharField()


class LoginResponseSerializer(serializers.Serializer):
    """Login to provide a response when a user is registering"""
    access = serializers.CharField()
    refresh = serializers.CharField()
    user = UserSerializer()

class UserStatusResponseSerializer(serializers.Serializer):
    is_online = serializers.BooleanField()
    last_seen = serializers.DateTimeField(allow_null=True)


class ProfilePhotoResponseSerializer(serializers.Serializer):
    """serializer to provide response for profile"""
    message = serializers.CharField()
    url = serializers.CharField()

class StatusUpdateSerializer(serializers.Serializer):
    """serializer for status update"""
    status = serializers.CharField()

class AccountSuspensionResponseSerializer(serializers.Serializer):
    message = serializers.CharField()

