from django_wrapper.serializers import MetaFieldsSerializer

from .models import WebsitePage


class WebsitePageSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = WebsitePage
        fields = []
