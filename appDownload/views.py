from django_wrapper.viewsets import PrivateModelViewSet

from .models import AppDownload
from .serializers import AppDownloadSerializer


# Search, filters and ordering come from the global filter backend.
class AppDownloadViewSet(PrivateModelViewSet):
    queryset = AppDownload.objects.all()
    serializer_class = AppDownloadSerializer
