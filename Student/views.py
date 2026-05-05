from rest_framework import status
from rest_framework.exceptions import NotFound, NotAcceptable
from rest_framework.response import Response
from rest_framework.viewsets import ViewSet

from Student.models import Student
from Student.serializers import StudentSerializer


# Create your views here.

class StudentViewSet(ViewSet):

    @staticmethod
    def list(request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)

    @staticmethod
    def create(request):

        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

        if not serializer.is_valid():
            raise NotAcceptable(serializer.errors)

        return Response(status=status.HTTP_201_CREATED)

    @staticmethod
    def partial_update(request, pk):
        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            raise NotFound()

        serializer = StudentSerializer(student, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()

        if not serializer.is_valid():
            raise NotAcceptable(serializer.errors)

        return Response(status=status.HTTP_201_CREATED)

    @staticmethod
    def retrieve(request, pk):

        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            raise NotFound()

        serializer = StudentSerializer(student)

        return Response(serializer.data, status=status.HTTP_200_OK)


    @staticmethod
    def destroy(request, pk):

        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            raise NotFound()

        student.delete()

        return Response({"success":"user deleted"}, status=status.HTTP_200_OK)
