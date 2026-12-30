from django_wrapper.serializers import MetaFieldsSerializer

from .models import Tutorial


class TutorialSerializer(MetaFieldsSerializer):
    class Meta(MetaFieldsSerializer.Meta):
        model = Tutorial
        fields = []
