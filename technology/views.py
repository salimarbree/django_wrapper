from django_wrapper.viewsets import PrivateModelViewSet

from .models import Technology
from .serializers import TechnologySerializer


# Search, filters and ordering come from the global filter backend.
class TechnologyViewSet(PrivateModelViewSet):
    queryset = Technology.objects.all()
    serializer_class = TechnologySerializer
