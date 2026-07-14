from django.urls import path

from apps.authorization.views import UserRegisterView, UserLoginView, logout_view

app_name = 'authorization'

urlpatterns = [
    path("login", UserLoginView.as_view(), name="login"),
    path("logout", logout_view, name="logout"),
    path("register", UserRegisterView.as_view(), name="register"),
]