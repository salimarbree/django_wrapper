from django_wrapper.serializers import MetaFieldsSerializer

from .models import Event


class EventSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = Event
        fields = []
