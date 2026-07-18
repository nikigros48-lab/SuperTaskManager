from django.db.models import QuerySet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import permissions, viewsets, filters
from django.contrib.auth.models import User
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework.reverse import reverse

from apps.tasks.filters import TaskFilter
from apps.tasks.models import Task
from apps.tasks.serializers import TaskSerializer, UserSerializer


# class TaskListView(generics.ListCreateAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer
#     permission_classes = [permissions.IsAuthenticated]
#
#     def perform_create(self, serializer):
#         serializer.save(author=self.request.user)

# class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
#     permission_classes = [permissions.IsAuthenticated]
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = TaskFilter
    search_fields = ['title', 'category__title', 'tags__title']
    ordering = ['-created_at']
    ordering_fields = ['title', 'priority', 'created_at']


    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    def get_queryset(self) -> QuerySet:
        return Task.objects.filter(author=self.request.user).distinct()




# class UserListView(generics.ListAPIView):
#     permission_classes = [permissions.IsAuthenticated]
#     queryset = User.objects.all()
#     serializer_class = UserSerializer
#
#
# class UserDetailView(generics.RetrieveAPIView):
#     permission_classes = [permissions.IsAuthenticated]
#     queryset = User.objects.all()
#     serializer_class = UserSerializer


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer


@api_view(['GET'])
def api_root(request: Request, format=None):
    return Response({
        "users": reverse("api:user-list", request=request, format=format),
        "tasks": reverse("api:task-list", request=request, format=format),
    })


