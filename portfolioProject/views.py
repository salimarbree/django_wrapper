from django_wrapper.viewsets import PrivateModelViewSet

from .models import PortfolioProject
from .serializers import PortfolioProjectSerializer


# Search, filters and ordering come from the global filter backend.
class PortfolioProjectViewSet(PrivateModelViewSet):
    queryset = PortfolioProject.objects.all()
    serializer_class = PortfolioProjectSerializer
