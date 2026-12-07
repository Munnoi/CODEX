from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)
from .views import RegisterView

urlpatterns = [
    path("register/", RegisterView.as_view(), name='register-view'),
    path("login/", TokenObtainPairView.as_view(), name='token-obtain-pair-view'), # name=token_obtain_pair
    path("api/token/refresh/", TokenRefreshView.as_view(), name='token-refresh'), # name=token_refresh
]