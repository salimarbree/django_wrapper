from django_wrapper.viewsets import PrivateModelViewSet

from .models import NavigationItem
from .serializers import NavigationItemSerializer


# Search, filters and ordering come from the global filter backend.
class NavigationItemViewSet(PrivateModelViewSet):
    queryset = NavigationItem.objects.select_related("parent").all()
    serializer_class = NavigationItemSerializer
