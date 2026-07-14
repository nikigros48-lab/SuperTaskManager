from django import forms
from apps.tasks.models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        exclude = ["author"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Название задачи"}),
            "description": forms.Textarea(attrs={"placeholder": "Описание..."}),
            "category": forms.Select(),
            "tags": forms.SelectMultiple(),
        }