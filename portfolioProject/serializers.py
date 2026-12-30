from django_wrapper.serializers import MetaFieldsSerializer

from .models import PortfolioProject


class PortfolioProjectSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = PortfolioProject
        fields = []
