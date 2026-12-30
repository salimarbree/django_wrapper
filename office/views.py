from django_wrapper.viewsets import PrivateModelViewSet

from .models import Office
from .serializers import OfficeSerializer


# Search, filters and ordering come from the global filter backend.
class OfficeViewSet(PrivateModelViewSet):
    queryset = Office.objects.all()
    serializer_class = OfficeSerializer
