from rest_framework import serializers

from Student.models import Student


class StudentSerializer(serializers.Serializer):
    class Meta:
        model = Student
        fields = ['id','name','last_name']
        extra_kwargs = {"id":{"read_only":True}}