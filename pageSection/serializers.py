from django_wrapper.serializers import MetaFieldsSerializer

from .models import PageSection


class PageSectionSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = PageSection
        fields = []
