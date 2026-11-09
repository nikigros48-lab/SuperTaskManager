from django_filters import rest_framework as filters
from apps.tasks.models import Task, Tag


class NumberInFilter(filters.BaseInFilter,filters.NumberFilter):
    pass


class TaskFilter(filters.FilterSet):
    title = filters.CharFilter(field_name='title', lookup_expr='icontains',)
    priority_range = filters.RangeFilter(field_name='priority',)
    priority = filters.ChoiceFilter(field_name='priority', choices=Task.Priority.choices)
    priorities = NumberInFilter(field_name='priority', lookup_expr='in',)
    status = filters.CharFilter(method='filter_status')
    category_title = filters.CharFilter(field_name='category__title', lookup_expr='icontains',)
    tags = filters.ModelMultipleChoiceFilter(
        field_name='tags__title', to_field_name="title",
        conjoined=True, queryset=Tag.objects.all(),)
    created_after = filters.DateFilter(field_name='created_at', lookup_expr='gte', )
    created_before = filters.DateFilter(field_name='created_at', lookup_expr='lte',)


    class Meta:
        model = Task
        fields = ['category']

    def filter_status(self, queryset, name, value):
        if not value:
            return queryset
        status_map = {
            'done': True,
            'active': False
        }
        if value not in status_map:
            return queryset.none()

        return queryset.filter(completed=status_map[value])