import django_filters

from .models import Task


class TaskFilter(django_filters.FilterSet):
    created_from = django_filters.DateTimeFilter(
        field_name='created_at',
        lookup_expr='gte',
    )
    created_to = django_filters.DateTimeFilter(
        field_name='created_at',
        lookup_expr='lte',
    )
    due_from = django_filters.DateFilter(
        field_name='due_date',
        lookup_expr='gte',
    )
    due_to = django_filters.DateFilter(
        field_name='due_date',
        lookup_expr='lte',
    )

    class Meta:
        model = Task
        fields = ['status', 'priority', 'created_from', 'created_to', 'due_from', 'due_to']
