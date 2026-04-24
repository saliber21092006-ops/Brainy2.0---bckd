from django.shortcuts import render
from .serializers import ObtainAccessTokenSerializer, RegisterUserSerializer, UserSerializer, ProfileSerializer, CourseSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Courses, Profile
# Create your views here.

class ObtainTokenView(TokenObtainPairView):
    serializer_class = ObtainAccessTokenSerializer

class RegisterUserView(generics.CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = RegisterUserSerializer
    queryset = User
    
class ProfileView_GP(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ProfileSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.error_messages, status=400)
    
    def get(self, request):
        profile = Profile.objects.filter(user_id = self.request.user.id)
        serializer = ProfileSerializer(profile, many=False)
        return Response(serializer.data, status=200)
    
class ListCourses(generics.ListAPIView):
    serializer_class = CourseSerializer
    queryset = Courses
    permission_classes = [AllowAny]