from django_wrapper.viewsets import PrivateModelViewSet

from .models import BrowserPlan
from .serializers import BrowserPlanSerializer


# Search, filters and ordering come from the global filter backend.
class BrowserPlanViewSet(PrivateModelViewSet):
    queryset = BrowserPlan.objects.all()
    serializer_class = BrowserPlanSerializer
