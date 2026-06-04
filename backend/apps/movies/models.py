from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.categories.models import Category


class Movie(models.Model):
    """Movie model with detailed information"""
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='movies'
    )
    title = models.CharField(max_length=255, db_index=True)
    year = models.IntegerField(
        validators=[MinValueValidator(1800), MaxValueValidator(2100)]
    )
    director = models.CharField(max_length=255)
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        validators=[MinValueValidator(0.0), MaxValueValidator(10.0)]
    )
    duration = models.IntegerField(help_text='Duration in minutes')
    country = models.CharField(max_length=100)
    poster_url = models.URLField(max_length=500)
    description = models.TextField()
    highlight = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['title']),
            models.Index(fields=['-created_at']),
            models.Index(fields=['rating']),
        ]

    def __str__(self):
        return f"{self.title} ({self.year})"
