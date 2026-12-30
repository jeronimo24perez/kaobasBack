from django.http import JsonResponse
from rest_framework import  generics, status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAdminUser
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly

from users.models import CustomUser
from users.serializers import UserSerializer
from users.services import auth_user_service, get_profile_by_token
# Create your views here.


class LoginView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        email = request.data.get('email')
        password = request.data.get('password')

        try:
            token = auth_user_service(email, password)
            response = JsonResponse({"status": status.HTTP_200_OK}, status=status.HTTP_200_OK)
            response.set_cookie(key='token', value=token, httponly=False, samesite='None', secure=True, max_age=60 * 60 * 24 * 7)
            return response
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class ProfileView(generics.GenericAPIView):


    def get(self, request, *args, **kwargs):
        token = request.COOKIES.get('token')

        if not token:
            auth_header = request.META.get('HTTP_AUTHORIZATION')
            if auth_header and auth_header.startswith('Token '):
                token = auth_header.split(' ')[1]
        try:
            user_data = get_profile_by_token(request, token)
            return JsonResponse({"message": user_data}, status=status.HTTP_200_OK)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)



class UserCreate(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        if response.status_code == status.HTTP_201_CREATED:
            token = response.data.get('token')
            if token:
                response.set_cookie(key='token', value=token, httponly=False, samesite='None', secure=True,  max_age=60 * 60 * 24 * 7)
        return response

