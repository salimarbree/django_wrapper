from django_wrapper.serializers import MetaFieldsSerializer

from .models import Technology


class TechnologySerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = Technology
        fields = []
