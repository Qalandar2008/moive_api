from rest_framework import serializers
from .models import Movie
from apps.categories.serializers import CategorySerializer


class MovieListSerializer(serializers.ModelSerializer):
    """Serializer for movie list with nested category"""
    category = CategorySerializer(read_only=True)
    
    class Meta:
        model = Movie
        fields = [
            'id', 'category', 'title', 'year', 'director',
            'rating', 'duration', 'country', 'poster_url',
            'description', 'highlight'
        ]


class MovieDetailSerializer(serializers.ModelSerializer):
    """Serializer for movie detail with nested category"""
    category = CategorySerializer(read_only=True)
    
    class Meta:
        model = Movie
        fields = [
            'id', 'category', 'title', 'year', 'director',
            'rating', 'duration', 'country', 'poster_url',
            'description', 'highlight', 'created_at', 'updated_at'
        ]


class MovieCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for creating and updating movies"""
    
    class Meta:
        model = Movie
        fields = [
            'category', 'title', 'year', 'director',
            'rating', 'duration', 'country', 'poster_url',
            'description', 'highlight'
        ]
