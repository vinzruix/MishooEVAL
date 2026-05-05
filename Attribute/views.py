from django.shortcuts import render
from rest_framework import status
from rest_framework.exceptions import NotAcceptable, NotFound
from rest_framework.response import Response
from rest_framework.viewsets import ViewSet

from Attribute.models import Attribute, Reach
from Attribute.serializers import AttributeSerializer, ReachSerializer


# Create your views here.

class AttributeViewSet(ViewSet):

    @staticmethod
    def list(request):
        attributes = Attribute.objects.all()

        serializer = AttributeSerializer(attributes,many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)

    @staticmethod
    def create(request):
        serializer = AttributeSerializer(data=request.data)

        if not serializer.is_valid():
            raise NotAcceptable()

        if serializer.is_valid():
            serializer.save()


        return Response({"success":"attribute created"}, status=status.HTTP_201_CREATED)

    @staticmethod
    def retrieve(request,pk):

        try:
            attribute = Attribute.objects.get(pk=pk)
        except Attribute.DoesNotExist:
            raise NotAcceptable()

        serializer = AttributeSerializer(attribute)


        return Response(serializer.data, status=status.HTTP_200_OK)


    @staticmethod
    def partial_update(request,pk):

        try:
            attribute = Attribute.objects.get(pk=pk)
        except Attribute.DoesNotExist:
            raise NotFound()

        serializer = AttributeSerializer(attribute,data=request.data, partial=True)

        if not serializer.is_valid():
            raise NotAcceptable()

        if serializer.is_valid():
            serializer.save()

        return Response({"success":"attribute edited"}, status=status.HTTP_201_CREATED)



    @staticmethod
    def destroy(request,pk):

        try:
            attribute = Attribute.objects.get(pk=pk)
        except Attribute.DoesNotExist:
            raise NotAcceptable()

        attribute.delete()


        return Response({"success":"attribute deleted"}, status=status.HTTP_200_OK)


class ReachViewSet(ViewSet):

    @staticmethod
    def list(request):
        reaches = Reach.objects.all()

        serializer = ReachSerializer(reaches, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)

    @staticmethod
    def create(request):
        serializer = ReachSerializer(data=request.data)

        if not serializer.is_valid():
            raise NotAcceptable()

        if serializer.is_valid():
            serializer.save()

        return Response({"success": "reach created"}, status=status.HTTP_201_CREATED)

    @staticmethod
    def retrieve(request, pk):

        try:
            reach = Reach.objects.get(pk=pk)
        except Reach.DoesNotExist:
            raise NotAcceptable()

        serializer = ReachSerializer(reach)

        return Response(serializer.data, status=status.HTTP_200_OK)

    @staticmethod
    def partial_update(request, pk):

        try:
            reach = Reach.objects.get(pk=pk)
        except Reach.DoesNotExist:
            raise NotFound()

        serializer = ReachSerializer(reach, data=request.data, partial=True)

        if not serializer.is_valid():
            raise NotAcceptable()

        if serializer.is_valid():
            serializer.save()

        return Response({"success": "reach edited"}, status=status.HTTP_201_CREATED)

    @staticmethod
    def destroy(request, pk):

        try:
            reach = Reach.objects.get(pk=pk)
        except Reach.DoesNotExist:
            raise NotAcceptable()

        reach.delete()

        return Response({"success": "reach deleted"}, status=status.HTTP_200_OK)
