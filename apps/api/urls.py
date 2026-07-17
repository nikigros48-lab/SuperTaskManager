from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.api.views import TaskViewSet, UserViewSet, api_root

app_name = "api"

router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')
router.register(r'users', UserViewSet, basename='user')
urlpatterns = [
    path('', api_root, name='root'),
    path('', include(router.urls)),
]