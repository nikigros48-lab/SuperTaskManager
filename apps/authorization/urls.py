from django.contrib.auth.views import LogoutView, LoginView
from django.urls import path

from apps.authorization.views import UserRegisterView

app_name = 'authorization'

urlpatterns = [
    path("login/", LoginView.as_view(template_name="authorization/login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("register/", UserRegisterView.as_view(), name="register"),
]