from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)
from .views import (
    RegisterView,
    EmailTokenObtainPairView,
    LogoutView,
    VerifyToken,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name='register-view'),
    path("login/", EmailTokenObtainPairView.as_view(), name='token-obtain-pair-view'), # name=token_obtain_pair
    path("logout/", LogoutView.as_view(), name='logout-view'),
    path("api/token/refresh/", TokenRefreshView.as_view(), name='token-refresh'), # name=token_refresh
    path("verify-token/", VerifyToken.as_view(), name='verify-token'),
]