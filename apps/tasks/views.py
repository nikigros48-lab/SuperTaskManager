from multiprocessing import context

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView, ListView

from apps.tasks.forms import TaskForm
from apps.tasks.models import Task

class UserTaskQuerysetMixin:
    class Meta:
        abstract = True

    def get_queryset(self) -> QuerySet[Task]:
        return self.model.objects.filter(author=self.request.user) #type:ignore


class UserTaskWithTagsMixin(UserTaskQuerysetMixin):
    def get_queryset(self):
        return super().get_queryset().prefetch_related("tags")


class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = "tasks/tasks.html"
    context_object_name = "tasks"

    def get_queryset(self):
        queryset = Task.objects.filter(author=self.request.user)

        title = self.request.GET.get("title", "").strip()
        priority = self.request.GET.get("priority", "").strip()

        if title:
            queryset = queryset.filter(title__icontains=title)
        if priority:
            try:
                priority = int(priority)
                queryset = queryset.filter(priority__icontains=priority)
            except ValueError:
                pass
        return queryset

    def get_context_data(self, **kwargs):
        context_data = super().get_context_data(**kwargs)

        context_data["search_title"] = self.request.GET.get("title", "")
        context_data["search_priority"] = self.request.GET.get("priority", "")
        context_data["is_search"] = bool(self.request.GET.get("title") or self.request.GET.get("priority"))
        return context_data


class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/task_create.html"
    context_object_name = "task"

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("tasks:task_read", kwargs={"pk": self.object.pk})


class TaskReadView(UserTaskWithTagsMixin, LoginRequiredMixin, DetailView):
    model = Task
    template_name = "tasks/task_detail.html"
    context_object_name = "task"


class TaskUpdateView(UserTaskWithTagsMixin, LoginRequiredMixin, UpdateView):
    model = Task
    template_name = "tasks/task_edit.html"
    context_object_name = "task"
    fields = "__all__"

    def get_success_url(self):
        return reverse("tasks:task_read", kwargs={"pk": self.object.pk})


class TaskDeleteView(UserTaskQuerysetMixin, LoginRequiredMixin, DeleteView):
    model = Task
    template_name = "tasks/task_delete.html"
    context_object_name = "task"
    success_url = reverse_lazy("tasks:task_list")


@login_required
def switch_status_task(request:HttpRequest, pk) -> HttpResponse:
    if request.method == "POST":
        task = get_object_or_404(Task, pk=pk, author=request.user)
        task.completed = not task.completed
        task.save()
    return redirect("tasks:task_read", pk=pk)

@login_required
def statistics(request):
    tasks = Task.objects.filter(author=request.user)
    completed_titles = [task.title for task in tasks.filter(completed=True)]
    not_completed_titles = [task.title for task in tasks.filter(completed=False)]
    response_text = (
        f"Завершенные задачи: {', '.join(completed_titles) if completed_titles else 'нет'}\n"
        f"Незавершенные задачи: {', '.join(not_completed_titles) if not_completed_titles else 'нет'}"
    )
    return HttpResponse(response_text, content_type='text/plain; charset=utf-8')