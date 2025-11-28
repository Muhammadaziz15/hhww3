from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator
from django.utils import timezone


def validate_year(value):
    """Validate that year is not in the future"""
    current_year = timezone.now().year
    if value > current_year:
        raise ValidationError(
            f'Year cannot be in the future. Current year is {current_year}.'
        )


class Movie(models.Model):
    title = models.CharField(
        max_length=255,
        validators=[MinLengthValidator(2)]
    )
    genre = models.CharField(max_length=100)
    description = models.TextField()
    year = models.IntegerField(validators=[validate_year])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.year})"

    class Meta:
        ordering = ['-created_at']
