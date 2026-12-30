from django_wrapper.serializers import MetaFieldsSerializer

from .models import Product


class ProductSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = Product
        fields = []
