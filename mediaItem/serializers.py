from django_wrapper.serializers import MetaFieldsSerializer

from .models import MediaItem


class MediaItemSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = MediaItem
        fields = []
