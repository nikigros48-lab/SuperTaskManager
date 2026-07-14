from django.urls import path
from apps.tasks.views import TaskListView, TaskCreateView, TaskUpdateView, TaskDeleteView, TaskReadView, \
    switch_status_task, statistics

app_name = 'tasks'

urlpatterns = [
    path("", TaskListView.as_view(), name='task_list'),
    path("create/", TaskCreateView.as_view(), name='task_create'),
    path("<int:pk>/", TaskReadView.as_view(), name='task_read'),
    path("edit/<int:pk>/", TaskUpdateView.as_view(), name='task_update'),
    path("delete/<int:pk>/", TaskDeleteView.as_view(), name='task_delete'),
    path("<int:pk>/switch_status/", switch_status_task, name='switch_status'),
    path("statistics/", statistics, name='statistics'),
]