from django_wrapper.viewsets import PrivateModelViewSet

from .models import Event
from .serializers import EventSerializer


# Search, filters and ordering come from the global filter backend.
class EventViewSet(PrivateModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
