from django_wrapper.serializers import MetaFieldsSerializer

from .models import Service


class ServiceSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = Service
        fields = []
