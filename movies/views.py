from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Movie
from .serializers import MovieSerializer


class IsAuthenticatedOrReadOnly(IsAuthenticatedOrReadOnly):
    """
    Allow any access to GET requests.
    Require authentication for POST, PUT, DELETE requests.
    """
    pass


class MovieViewSet(viewsets.ModelViewSet):
    """
    A viewset that provides the standard actions.
    
    - GET /api/movies/ - List all movies (public)
    - GET /api/movies/<id>/ - Retrieve a movie (public)
    - POST /api/movies/ - Create a new movie (authenticated only)
    - PUT /api/movies/<id>/ - Update a movie (authenticated only)
    - DELETE /api/movies/<id>/ - Delete a movie (authenticated only)
    """
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_permissions(self):
        """
        Override to set specific permissions for different actions.
        GET requests are public, other methods require authentication.
        """
        if self.request.method == 'GET':
            permission_classes = []
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]
