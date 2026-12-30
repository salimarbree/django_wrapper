from django_wrapper.viewsets import PrivateModelViewSet

from .models import Service
from .serializers import ServiceSerializer


# Search, filters and ordering come from the global filter backend.
class ServiceViewSet(PrivateModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
