from django_wrapper.serializers import MetaFieldsSerializer

from .models import FAQ


class FAQSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = FAQ
        fields = []
