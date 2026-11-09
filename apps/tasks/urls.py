from django.urls import path
from apps.tasks.views import TaskListView, TaskCreateView, TaskUpdateView, TaskDeleteView, TaskReadView, \
    switch_status_task, statistics

app_name = 'tasks'

urlpatterns = [
    path("", TaskListView.as_view(), name='list'),
    path("create/", TaskCreateView.as_view(), name='create'),
    path("<int:pk>/", TaskReadView.as_view(), name='read'),
    path("edit/<int:pk>/", TaskUpdateView.as_view(), name='update'),
    path("delete/<int:pk>/", TaskDeleteView.as_view(), name='delete'),
    path("<int:pk>/switch_status/", switch_status_task, name='switch_status'),
    path("statistics/", statistics, name='statistics'),
]