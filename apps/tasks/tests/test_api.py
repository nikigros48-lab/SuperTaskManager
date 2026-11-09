import pytest
from rest_framework import status

from apps.tasks.models import Task

pytestmark = pytest.mark.django_db


def test_get_tasks_return_only_author_tasks(auth_client_api, make_user, make_task, url):
    test_user = make_user()
    make_task(author=test_user)
    make_task(author=auth_client_api.user)

    response = auth_client_api.get(url("api_list"))

    assert response.status_code == status.HTTP_200_OK
    assert response.data["count"] == 1
    assert response.data["results"][0]["author"] == auth_client_api.user.username

def test_create_task_sets_author_auto(auth_client_api, url):
    payload = {
        "title": "Задача",
        "priority": Task._meta.get_field("priority").default,
    }

    response = auth_client_api.post(url("api_list"), data=payload, format="json")

    assert response.status_code == status.HTTP_201_CREATED
    task = Task.objects.get(pk=response.data["id"])
    assert task.author == auth_client_api.user
    assert task.title == payload["title"]


def test_user_can_only_see_themselves(auth_client_api, make_user, url):
    make_user()

    response = auth_client_api.get(url("api_user_list"))

    assert response.data["count"] == 1
    assert len(response.data["results"]) == 1
    assert response.data["results"][0]["username"] == auth_client_api.user.username