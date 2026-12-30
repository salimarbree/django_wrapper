from django_wrapper.serializers import MetaFieldsSerializer

from .models import BrowserPlan


class BrowserPlanSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = BrowserPlan
        fields = []
