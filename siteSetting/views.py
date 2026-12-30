from django_wrapper.viewsets import PrivateModelViewSet

from .models import SiteSetting
from .serializers import SiteSettingSerializer


# Search, filters and ordering come from the global filter backend.
class SiteSettingViewSet(PrivateModelViewSet):
    queryset = SiteSetting.objects.all()
    serializer_class = SiteSettingSerializer
