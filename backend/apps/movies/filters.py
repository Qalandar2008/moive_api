import django_filters
from .models import Movie


class MovieFilter(django_filters.FilterSet):
    """Filter for movies by category slug or name"""
    category = django_filters.CharFilter(field_name='category__slug', lookup_expr='iexact')
    
    class Meta:
        model = Movie
        fields = ['category']
