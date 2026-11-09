from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView, ListView
from apps.tasks.forms import TaskForm
from apps.tasks.models import Task


class UserTaskQuerysetMixin:
    def get_queryset(self) -> QuerySet[Task]:
        return super().get_queryset().filter(author=self.request.user) #type:ignore


class TaskListView(LoginRequiredMixin, UserTaskQuerysetMixin, ListView):
    model = Task
    template_name = "tasks/tasks.html"
    context_object_name = "tasks"

    def get_queryset(self):
        qs = super().get_queryset()

        title = self.request.GET.get("title", "").strip()
        priority = self.request.GET.get("priority", "").strip()

        if title:
            qs = qs.filter(title__icontains=title)

        if priority.isdigit():
            qs = qs.filter(priority=int(priority))

        return qs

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


class TaskReadView(LoginRequiredMixin, UserTaskQuerysetMixin, DetailView):
    model = Task
    template_name = "tasks/task_detail.html"
    context_object_name = "task"

    def get_queryset(self):
        return super().get_queryset().prefetch_related("tags")


class TaskUpdateView(LoginRequiredMixin, UserTaskQuerysetMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/task_edit.html"
    context_object_name = "task"


class TaskDeleteView(LoginRequiredMixin, UserTaskQuerysetMixin, DeleteView):
    model = Task
    template_name = "tasks/task_delete.html"
    context_object_name = "task"
    success_url = reverse_lazy("tasks:list")


@login_required
@require_POST
def switch_status_task(request:HttpRequest, pk) -> HttpResponse:
    task = get_object_or_404(Task, pk=pk, author=request.user)
    task.completed = not task.completed
    task.save(update_fields=["completed"])
    return redirect("tasks:read", pk=pk)

@login_required
def statistics(request):
    tasks = Task.objects.filter(author=request.user)
    done = ", ".join(tasks.filter(completed=True).values_list("title", flat=True)) or "нет"
    active = ", ".join(tasks.filter(completed=False).values_list("title", flat=True)) or "нет"
    return HttpResponse(
        f"Завершенные задачи: {done}\nНезавершенные задачи: {active}",
        content_type="text/plain; charset=utf-8",
    )