import random
from django.contrib.auth import authenticate
from rest_framework import generics, status
from rest_framework.authtoken.models import Token
from rest_framework.response import Response

from .models import ConfirmCode, CustomUser
from .serializers import ConfirmCodeSerializer, UserLoginSerializer, UserRegisterSerializer


class RegistrationAPIView(generics.GenericAPIView):
    serializer_class = UserRegisterSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

        user = CustomUser.objects.create_user(
            email=serializer.validated_data['email'],
            password=serializer.validated_data['password'],
            phone_number=serializer.validated_data.get('phone_number') or None,
            is_active=False,
        )
        code = str(random.randint(100000, 999999))
        ConfirmCode.objects.create(user=user, code=code)

        return Response(
            {
                'message': 'Пользователь создан! Подтвердите email с помощью кода.',
                'user_id': user.id,
                'confirm_code': code,
            },
            status=status.HTTP_201_CREATED,
        )


class ConfirmUserAPIView(generics.GenericAPIView):
    serializer_class = ConfirmCodeSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = CustomUser.objects.get(email=serializer.validated_data['email'])
            confirm_obj = ConfirmCode.objects.get(user=user, code=serializer.validated_data['code'])
        except (CustomUser.DoesNotExist, ConfirmCode.DoesNotExist):
            return Response({'error': 'Неверный email или код подтверждения!'}, status=status.HTTP_400_BAD_REQUEST)

        user.is_active = True
        user.save()
        confirm_obj.delete()
        return Response({'message': 'Аккаунт успешно подтверждён!'}, status=status.HTTP_200_OK)


class AuthorizationAPIView(generics.GenericAPIView):
    serializer_class = UserLoginSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(
            email=serializer.validated_data['email'],
            password=serializer.validated_data['password'],
        )
        if user:
            token, _ = Token.objects.get_or_create(user=user)
            return Response({'key': token.key}, status=status.HTTP_200_OK)
        return Response({'error': 'Неверный email или пароль, либо аккаунт не активирован!'}, status=status.HTTP_401_UNAUTHORIZED)
