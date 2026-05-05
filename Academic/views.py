from django.shortcuts import render
from rest_framework import status
from rest_framework.exceptions import NotFound, NotAcceptable
from rest_framework.response import Response
from rest_framework.viewsets import ViewSet

from Academic.models import Subject
from Academic.serializers import SubjectSerializer


# Create your views here.


class SubjectViewSet(ViewSet):

    @staticmethod
    def create(request):
        serializer = SubjectSerializer(data=request.data)

        if not serializer.is_valid():
            raise NotAcceptable()


        if serializer.is_valid():
            serializer.save()

        return Response({"success":"Subject created"}, status=status.HTTP_201_CREATED)



    @staticmethod
    def list(request):
        subjects = Subject.objects.all()
        serializer = SubjectSerializer(subjects,many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)


    @staticmethod
    def retrieve(request, pk):

        try:
            subject = Subject.objects.get(pk=pk)
        except Subject.DoesNotExist:
            raise NotFound()

        serializer = SubjectSerializer(subject)

        return Response(serializer.data, status=status.HTTP_200_OK)

    @staticmethod
    def partial_update(request,pk):
        try:
            subject = Subject.objects.get(pk=pk)
        except Subject.DoesNotExist:
            raise NotFound()


        serializer = SubjectSerializer(subject,data=request.data, partial=True)

        if not serializer.is_valid():
            raise NotAcceptable()

        if serializer.is_valid():
            serializer.save()

        return Response({"success":"Subject updated"}, status=status.HTTP_201_CREATED)

    @staticmethod
    def destroy(request, pk):
        try:
            subject = Subject.objects.get(pk=pk)
        except Subject.DoesNotExist:
            raise NotFound()

        subject.delete()

        return Response({"success":"Subject deleted"}, status=status.HTTP_200_OK)





