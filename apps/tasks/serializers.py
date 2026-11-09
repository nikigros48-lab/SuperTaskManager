from rest_framework import serializers
from django.contrib.auth.models import User

from apps.tasks.models import Task


class TaskSerializer(serializers.ModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name='tasks_api:task-detail')
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = Task
        fields = '__all__'


class UserSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name='tasks_api:user-detail')
    tasks = serializers.HyperlinkedRelatedField(
        many=True,
        view_name='tasks_api:task-detail',
        read_only=True,
    )

    class Meta:
        model = User
        fields = ["url", "id", "username", "tasks"]