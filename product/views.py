from django_wrapper.viewsets import PrivateModelViewSet

from .models import Product
from .serializers import ProductSerializer


# Search, filters and ordering come from the global filter backend.
class ProductViewSet(PrivateModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
