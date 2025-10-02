from django.urls import path
from .views import RegisterView, LoginView,UserProfileView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('', RegisterView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('token/', TokenRefreshView.as_view(), name='token_refresh'),
    path("profile/", UserProfileView.as_view(), name="profile"),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"), 
]
