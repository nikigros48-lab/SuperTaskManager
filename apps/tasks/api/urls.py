from rest_framework.routers import DefaultRouter
from apps.tasks.api.views import TaskViewSet, UserViewSet


app_name = "tasks_api"

router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')
router.register(r'users', UserViewSet, basename='user')
urlpatterns = router.urls