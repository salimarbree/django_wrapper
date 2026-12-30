from django_wrapper.serializers import MetaFieldsSerializer

from .models import AppDownload


class AppDownloadSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = AppDownload
        fields = []
