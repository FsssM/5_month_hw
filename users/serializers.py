from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from .models import CustomUser, validate_kg_phone


class UserRegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(min_length=4, write_only=True)
    phone_number = serializers.CharField(required=False, allow_blank=True, allow_null=True)

    def validate_email(self, email):
        if CustomUser.objects.filter(email=email).exists():
            raise ValidationError("Пользователь с таким email уже существует!")
        return email

    def validate_phone_number(self, phone_number):
        if phone_number:
            try:
                validate_kg_phone(phone_number)
            except Exception as e:
                raise ValidationError(str(e.message if hasattr(e, 'message') else e))
        return phone_number


class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)


class ConfirmCodeSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(min_length=6, max_length=6)
