from django_wrapper.viewsets import PrivateModelViewSet

from .models import PageSection
from .serializers import PageSectionSerializer


# Search, filters and ordering come from the global filter backend.
class PageSectionViewSet(PrivateModelViewSet):
    queryset = PageSection.objects.select_related("page").all()
    serializer_class = PageSectionSerializer
