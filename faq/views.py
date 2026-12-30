from django_wrapper.viewsets import PrivateModelViewSet

from .models import FAQ
from .serializers import FAQSerializer


# Search, filters and ordering come from the global filter backend.
class FAQViewSet(PrivateModelViewSet):
    queryset = FAQ.objects.all()
    serializer_class = FAQSerializer
