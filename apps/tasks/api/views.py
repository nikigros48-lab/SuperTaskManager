from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, filters
from django.contrib.auth.models import User
from apps.tasks.filters import TaskFilter
from apps.tasks.models import Task
from apps.tasks.serializers import TaskSerializer, UserSerializer


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = TaskFilter
    search_fields = ['title', 'category__title', 'tags__title']
    ordering = ['-created_at']
    ordering_fields = ['title', 'priority', 'created_at']

    def get_queryset(self):
        return (Task.objects.filter(author=self.request.user)
                .select_related("author", "category")
                .prefetch_related("tags")
                .distinct()
                )

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = UserSerializer

    def get_queryset(self):
        return User.objects.filter(pk=self.request.user.pk).prefetch_related("tasks").order_by('pk')