from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import UserRegistrationSerializer
from .services import AuthService


class UserRegistrationView(APIView):

    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = AuthService.register_user(serializer)

        return Response(
            {
                "message": "User registered successfully",
                "user_id": user.id
            },
            status=status.HTTP_201_CREATED
        )


class UserLoginView(APIView):

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        tokens = AuthService.login_user(username, password)

        return Response(tokens, status=status.HTTP_200_OK)