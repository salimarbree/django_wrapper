from django_wrapper.serializers import MetaFieldsSerializer

from .models import Office


class OfficeSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = Office
        fields = []
