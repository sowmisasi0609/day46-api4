import django_filters
from .models import Movie

class MovieFilter(django_filters.FilterSet):
    # Genre filter (icontains)
    genre = django_filters.CharFilter(field_name='genre', lookup_expr='icontains')
    
    # Date range filter
    release_date_after = django_filters.DateFilter(field_name='release_date', lookup_expr='gte')
    release_date_before = django_filters.DateFilter(field_name='release_date', lookup_expr='lte')
    
    # Rating range filter
    rating_min = django_filters.NumberFilter(field_name='rating', lookup_expr='gte')
    rating_max = django_filters.NumberFilter(field_name='rating', lookup_expr='lte')

    class Meta:
        model = Movie
        fields = [
            'genre',
            'release_date_after',
            'release_date_before',
            'rating_min',
            'rating_max'
        ]
