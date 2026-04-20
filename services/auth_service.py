from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token


class AuthService:

    @staticmethod
    def register_user(data):
        user = User.objects.create_user(
            username=data['username'],
            password=data['password']
        )
        Token.objects.create(user=user)
        return user

    @staticmethod
    def login_user(username, password):
        user = authenticate(username=username, password=password)
        if not user:
            return None
        token, _ = Token.objects.get_or_create(user=user)
        return token
