from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,   # login
    TokenRefreshView,      # refresh
    TokenBlacklistView,    # logout
)
from .views import RegisterView, ProfileView

urlpatterns = [
    path('auth/register/', RegisterView.as_view()),
    path('auth/login/', TokenObtainPairView.as_view()),
    path('auth/refresh/',TokenRefreshView.as_view()),
    path('auth/logout/', TokenBlacklistView.as_view()),
    path('auth/me/', ProfileView.as_view()),
]