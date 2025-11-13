from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter

from .models import Movie
from .serializers import MovieSerializer
from .filters import MovieFilter
from .pagination import MoviePagination


class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all().order_by('-rating', 'release_date')  
    serializer_class = MovieSerializer

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = MovieFilter

    # Sorting fields
    ordering_fields = ['rating', 'release_date']

    # Allow multi-field sorting via ?ordering=release_date,rating
    ordering = ['-rating', 'release_date']

    pagination_class = MoviePagination

