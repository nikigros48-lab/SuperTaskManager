from django.contrib import admin

from apps.tasks.models import Task, Category, Tag


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "priority", "author", "created_at"]
    search_fields = ["id", "title", "priority", "author__username"]
    ordering = ["-id"]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["id", "title"]
    search_fields = ["id", "title"]
    ordering = ["id"]

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ["id", "title"]
    search_fields = ["id", "title"]
    ordering = ["id"]