from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse


class Task(models.Model):
    class Priority(models.IntegerChoices):
        HIGH = 1, "Высокий"
        MEDIUM = 2, "Средний"
        LOW = 3, "Низкий"

    title = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(verbose_name="Описание", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    priority = models.IntegerField(default=Priority.LOW, choices=Priority.choices, verbose_name="Приоритет")
    estimated_hours = models.IntegerField(blank=True, null=True, verbose_name="Предполагаемые часы")
    completed = models.BooleanField(default=False, verbose_name="Выполнена")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор", related_name="tasks")
    category = models.ForeignKey("Category", on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Категория", related_name="tasks")
    tags = models.ManyToManyField("Tag", blank=True, related_name="tasks")

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'

    def get_absolute_url(self):
        return reverse("tasks:read", kwargs={"pk": self.pk})

    def __str__(self):
        return self.title


class Category(models.Model):
    title = models.CharField(max_length=200, unique=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.title


class Tag(models.Model):
    title = models.CharField(max_length=200, unique=True)

    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"

    def __str__(self):
        return self.title