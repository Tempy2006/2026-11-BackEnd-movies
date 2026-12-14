from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiExample, extend_schema
from rest_framework import status, viewsets

from movies.models import Movie, StreamingChannel
from movies.permissions import IsAdminOrReadOnly, IsOwnerOrReadOnly
from movies.serializers import MovieSerializer, StreamingChannelSerializer

__all__ = [
    "MovieViewSet",
    "StreamingChannelViewSet",
]

BAD_REQUEST_RESPONSE = OpenApiExample(
    "Bad Request",
    value={"message": "Bad Request"},
    status_codes=[status.HTTP_400_BAD_REQUEST],
)


@extend_schema(
    responses={
        status.HTTP_200_OK: MovieSerializer,
        status.HTTP_400_BAD_REQUEST: OpenApiTypes.OBJECT,
    },
    examples=[BAD_REQUEST_RESPONSE],
)
class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [IsOwnerOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


@extend_schema(
    responses={
        status.HTTP_200_OK: StreamingChannelSerializer,
        status.HTTP_400_BAD_REQUEST: OpenApiTypes.OBJECT,
    },
    examples=[BAD_REQUEST_RESPONSE],
)
class StreamingChannelViewSet(viewsets.ModelViewSet):
    queryset = StreamingChannel.objects.all()
    serializer_class = StreamingChannelSerializer
    permission_classes = [IsAdminOrReadOnly]
