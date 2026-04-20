from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.tokens import RefreshToken


class AuthService:

    @staticmethod
    def register_user(serializer):
        return serializer.save()

    @staticmethod
    def login_user(username, password):
        user = authenticate(username=username, password=password)

        if not user:
            raise AuthenticationFailed("Invalid credentials")

        tokens = RefreshToken.for_user(user)

        return {
            "access": str(tokens.access_token),
            "refresh": str(tokens),
        }
