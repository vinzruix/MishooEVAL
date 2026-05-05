from rest_framework import serializers

from Evaluation.models import Evaluation


class EvaluationSerializer(serializers.Serializer):
    class Meta:
        model = Evaluation
        fields = ['id','reach','score','evaluator']
        extra_kwargs = {"id":{"read_only": True}}