from rest_framework import serializers
from django.contrib.auth.models import User

from apps.tasks.models import Task, Category, Tag


class TaskSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name='api:task-detail')
    author = serializers.ReadOnlyField(source='author.username')
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    tags = serializers.PrimaryKeyRelatedField(many=True, queryset=Tag.objects.all())

    class Meta:
        model = Task
        fields = '__all__'
        read_only_fields = ('id', 'author',)


class UserSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name='api:user-detail')
    tasks = serializers.HyperlinkedRelatedField(
        many=True,
        view_name='api:task-detail',
        read_only=True,
    )

    class Meta:
        model = User
        fields = ["url", "id", "username", "tasks"]