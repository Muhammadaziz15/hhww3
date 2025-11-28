from rest_framework import serializers
from django.utils import timezone
from .models import Movie


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['id', 'title', 'genre', 'description', 'year', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_title(self, value):
        """Validate that title has at least 2 characters"""
        if len(value) < 2:
            raise serializers.ValidationError(
                "Title must have at least 2 characters."
            )
        return value

    def validate_year(self, value):
        """Validate that year is not in the future"""
        current_year = timezone.now().year
        if value > current_year:
            raise serializers.ValidationError(
                f"Year cannot be in the future. Current year is {current_year}."
            )
        return value
