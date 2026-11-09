from dataclasses import dataclass, asdict, replace

import pytest

from apps.tasks.models import Task

pytestmark = pytest.mark.django_db

@dataclass
class TaskValidData:
    title: str = "TestCreatedTask"
    description: str = "TestCreatedTaskDescription"
    priority: int = Task.Priority.MEDIUM
    estimated_hours: int = 1
    completed: bool = False

    def as_dict(self) -> dict:
        return asdict(self)


def test_created_task_post_success(auth_client, url):
    data = TaskValidData()

    response = auth_client.post(url("create"), data.as_dict())

    assert response.status_code == 302
    assert Task.objects.count() == 1

    task = Task.objects.latest("id")

    assert task.title == data.title
    assert task.description == data.description
    assert task.priority == data.priority
    assert task.estimated_hours == data.estimated_hours
    assert task.completed == data.completed
    assert task.author == auth_client.user
    assert response["Location"] == url("read", pk=task.id)


@pytest.mark.parametrize(
    "scenario_name, bad_data",[
        ("title is empty", {"title": ""}),
        ("title too long", {"title": "a" * 201}),
    ]
)
def test_created_task_post_failure(auth_client, url, scenario_name, bad_data):
    valid_data = TaskValidData()
    invalid_data = replace(valid_data, **bad_data)

    response = auth_client.post(url("create"), invalid_data.as_dict())

    assert response.status_code == 200
    assert Task.objects.count() == 0
    assert response.context["form"].errors


def test_create_task_form_rejects_unknown_priority(auth_client, url):
    response = auth_client.post(url("create"), {"title": "x", "priority": 999})

    assert response.status_code == 200
    assert "priority" in response.context["form"].errors
    assert Task.objects.count() == 0


def test_api_rejects_unknown_priority(auth_client_api, url):
    response = auth_client_api.post(url("api_list"), {"title": "x", "priority": 999}, format="json")

    assert response.status_code == 400
    assert "priority" in response.data