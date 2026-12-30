from django_wrapper.viewsets import PrivateModelViewSet

from .models import Integration
from .serializers import IntegrationSerializer


# Search, filters and ordering come from the global filter backend.
class IntegrationViewSet(PrivateModelViewSet):
    queryset = Integration.objects.all()
    serializer_class = IntegrationSerializer
