from django_wrapper.viewsets import PrivateModelViewSet

from .models import MediaItem
from .serializers import MediaItemSerializer


# Search, filters and ordering come from the global filter backend.
class MediaItemViewSet(PrivateModelViewSet):
    queryset = MediaItem.objects.all()
    serializer_class = MediaItemSerializer
