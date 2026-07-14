from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
from apps.authorization.forms import CustomUserCreationForm, CustomUserAuthenticationForm


class UserLoginView(LoginView):
    template_name = "authorization/login.html"
    form_class = CustomUserAuthenticationForm


class UserRegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = "authorization/registration.html"

    def get_success_url(self):
        return reverse_lazy("tasks:task_list")

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        self.request.session.save()
        return redirect(self.get_success_url())


def logout_view(request):
    logout(request)
    return redirect("info:home")