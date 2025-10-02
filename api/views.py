from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from .serializers import RegisterSerializer, LoginSerializer,TokenInputSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import UntypedToken
from rest_framework_simplejwt.exceptions import InvalidToken, TokenError
from rest_framework_simplejwt.authentication import JWTAuthentication

# Signup View
class RegisterView(GenericAPIView):
    serializer_class = RegisterSerializer


    def get(self, request):
        serializer = self.get_serializer()
        return Response({
            "fields": serializer.fields.keys()
        }, status=200)

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "User Registered Successfully. Please login now. For login type in search bar /login after port number"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Login View
class LoginView(GenericAPIView):
    serializer_class = LoginSerializer

    def get(self, request):
        
        return Response({"msg": "Login Page (use POST with username & password)"})
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = authenticate(username=serializer.data['username'], password=serializer.data['password'])

        if user is not None:
            refresh = RefreshToken.for_user(user)
            access_token = str(refresh.access_token)
            refresh_token = str(refresh) 
            return Response({
                "msg": "Login successful (Please copy both access token & refresh token)",
                "access": access_token,
                "refresh": refresh_token,
                "profile_details":"Go to /profile/ after the port number, provide your access token, and you will receive your profile details."
                
            }, status=200)
        else:
            return Response({"error": "Invalid username or password"}, status=400)


class UserProfileView(GenericAPIView):
    permission_classes = [AllowAny]  
    serializer_class = TokenInputSerializer

    def get(self, request):
        return Response({
            "msg": "You can POST your access_token here to view profile"
        })

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        token = serializer.validated_data["access_token"]

        try:
            UntypedToken(token) 
            auth = JWTAuthentication()
            validated_token = auth.get_validated_token(token)
            user = auth.get_user(validated_token)

            return Response({
                "msg": "Your Profile Information",
                "username": user.username,
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "token_expiry": "Access token will expire in 5 minutes...you will find refresh token in login page",
                "refresh_token":"Go to /refresh/ after the port number to get a new access token using your refresh token."
            }, status=200)

        except (InvalidToken, TokenError):
            return Response({"error": "Invalid or expired token"}, status=status.HTTP_401_UNAUTHORIZED)