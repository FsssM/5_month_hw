import random
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import ConfirmCode
from .serializers import ConfirmCodeSerializer, UserLoginSerializer, UserRegisterSerializer


@api_view(['POST'])
def registration_api_view(request):
    serializer = UserRegisterSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(data={'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    username = serializer.validated_data.get('username')
    password = serializer.validated_data.get('password')

    # Неактивный пользователь
    user = User.objects.create_user(username=username, password=password, is_active=False)

    # Генерация
    random_code = str(random.randint(100000, 999999))
    ConfirmCode.objects.create(user=user, code=random_code)

    return Response(
        data={
            'message': 'Пользователь создан! Подтвердите аккаунт с помощью кода.',
            'user_id': user.id,
            'confirm_code': random_code,
        },
        status=status.HTTP_201_CREATED,
    )


@api_view(['POST'])
def confirm_user_api_view(request):
    serializer = ConfirmCodeSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(data={'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    username = serializer.validated_data.get('username')
    code = serializer.validated_data.get('code')

    try:
        user = User.objects.get(username=username)
        confirm_obj = ConfirmCode.objects.get(user=user, code=code)
    except (User.DoesNotExist, ConfirmCode.DoesNotExist):
        return Response(
            data={'error': 'Неверное имя пользователя или код подтверждения!'},
            status=status.HTTP_400_BAD_REQUEST,
        )

    # Активация
    user.is_active = True
    user.save()
    confirm_obj.delete()

    return Response(
        data={'message': 'Аккаунт успешно подтверждён и активирован!'},
        status=status.HTTP_200_OK,
    )


@api_view(['POST'])
def authorization_api_view(request):
    serializer = UserLoginSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(data={'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    username = serializer.validated_data.get('username')
    password = serializer.validated_data.get('password')

    user = authenticate(username=username, password=password)
    if user is not None:
        token, _ = Token.objects.get_or_create(user=user)
        return Response(data={'key': token.key}, status=status.HTTP_200_OK)

    return Response(
        data={'error': 'Неверный логин или пароль, либо аккаунт не активирован!'},
        status=status.HTTP_401_UNAUTHORIZED,
    )
