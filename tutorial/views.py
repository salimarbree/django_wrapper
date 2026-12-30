from django_wrapper.viewsets import PrivateModelViewSet

from .models import Tutorial
from .serializers import TutorialSerializer


# Search, filters and ordering come from the global filter backend.
class TutorialViewSet(PrivateModelViewSet):
    queryset = Tutorial.objects.all()
    serializer_class = TutorialSerializer
