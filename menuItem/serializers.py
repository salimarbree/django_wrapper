from django_wrapper.serializers import MetaFieldsSerializer

from .models import NavigationItem


class NavigationItemSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = NavigationItem
        fields = []
