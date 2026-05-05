from rest_framework import serializers

from Academic.models import Subject


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ["name","key","teacher","judge"]