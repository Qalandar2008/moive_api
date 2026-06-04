from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Movie
from .serializers import (
    MovieListSerializer,
    MovieDetailSerializer,
    MovieCreateUpdateSerializer
)
from .filters import MovieFilter


class MovieViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing movies.
    Supports filtering by category, searching, and ordering.
    """
    queryset = Movie.objects.select_related('category').all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = MovieFilter
    search_fields = ['title', 'description', 'director']
    ordering_fields = ['title', 'year', 'rating', 'created_at']
    ordering = ['-created_at']

    def get_serializer_class(self):
        """Return appropriate serializer based on action"""
        if self.action == 'retrieve':
            return MovieDetailSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return MovieCreateUpdateSerializer
        return MovieListSerializer
