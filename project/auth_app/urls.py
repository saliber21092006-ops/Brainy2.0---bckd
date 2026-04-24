from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('token/access/', views.ObtainTokenView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('register/', views.RegisterUserView.as_view()),
    path('profile/', views.ProfileView_GP.as_view()),
    path('courses/', views.ListCourses.as_view()),
]
