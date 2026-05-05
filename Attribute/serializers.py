from rest_framework import serializers

from Attribute.models import Attribute, Reach


class AttributeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attribute
        fields = ["id","name","kind","subject","value"]
        extra_kwargs = {"id":{"read_only":True}}

class ReachSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reach
        fields = ["id","attribute","description","value","values_description"]
        extra_kwargs = {"id":{"read_only":True}}