from django.contrib import admin
from .models import Movie


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    """Admin interface for Movie model"""
    list_display = ['title', 'year', 'director', 'category', 'rating', 'created_at']
    list_filter = ['category', 'year', 'rating']
    search_fields = ['title', 'director', 'description']
    readonly_fields = ['created_at', 'updated_at']
    list_per_page = 20
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'year', 'director', 'category')
        }),
        ('Details', {
            'fields': ('rating', 'duration', 'country', 'poster_url')
        }),
        ('Content', {
            'fields': ('description', 'highlight')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
