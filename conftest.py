from itertools import count
import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from apps.tasks.models import Task

URL_NAMES = {
    "list": "tasks:list",
    "create": "tasks:create",
    "read": "tasks:read",
    "update": "tasks:update",
    "delete": "tasks:delete",
    "api_list": "tasks_api:task-list",
    "api_create": "tasks_api:task-list",
    "api_read": "tasks_api:task-detail",
    "api_update": "tasks_api:task-detail",
    "api_delete": "tasks_api:task-detail",
    "api_user_list": "tasks_api:user-list",
}


@pytest.fixture
def url():
    def _url(alias: str, **kwargs) -> str:
        return reverse(URL_NAMES[alias], kwargs=kwargs or None)
    return _url

@pytest.fixture
def make_user(django_user_model):
    counter = count(1)

    def _create_user(
            first_name : str = "",
            last_name : str = "",
            username : str = None,
            email : str = "test@mail.ru",
            password : str = "testTest2214!",
            **kwargs
    ):

        if username is None:
            n: int = next(counter)
            username = f"TestUser{n}"

        user = django_user_model.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            password=password,
            **kwargs
        )
        user.raw_password = password

        return user
    return _create_user

@pytest.fixture
def make_task(make_user):
    def _create_task(
            title: str = "TestCreatedTask",
            description: str = "TestCreatedTaskDescription",
            priority: Task.Priority = Task._meta.get_field("priority").default,
            estimated_hours: int = 1,
            completed: bool = Task._meta.get_field("completed").default,
            author = None,
            **kwargs
    ):
        if author is None:
            author = auth_client.user

        return Task.objects.create(
            title=title,
            description=description,
            priority=priority,
            estimated_hours=estimated_hours,
            completed=completed,
            author=author,
            **kwargs
        )
    return _create_task


@pytest.fixture
def auth_client(client, make_user):
    client.user = make_user()
    client.force_login(client.user)
    return client

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def auth_client_api(api_client, make_user):
    api_client.user = make_user()
    api_client.force_authenticate(user=api_client.user)
    return api_client