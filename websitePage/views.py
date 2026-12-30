from django_wrapper.viewsets import PrivateModelViewSet

from .models import WebsitePage
from .serializers import WebsitePageSerializer


# Search, filters and ordering come from the global filter backend.
class WebsitePageViewSet(PrivateModelViewSet):
    queryset = WebsitePage.objects.all()
    serializer_class = WebsitePageSerializer
