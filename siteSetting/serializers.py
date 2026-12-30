from django_wrapper.serializers import MetaFieldsSerializer

from .models import SiteSetting


class SiteSettingSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = SiteSetting
        fields = []
