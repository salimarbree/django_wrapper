from django_wrapper.serializers import MetaFieldsSerializer

from .models import Integration


class IntegrationSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = Integration
        fields = []
