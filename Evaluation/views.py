from django.shortcuts import render
from rest_framework import status
from rest_framework.exceptions import NotFound, NotAcceptable
from rest_framework.response import Response
from rest_framework.viewsets import ViewSet

from Evaluation.models import Evaluation
from Evaluation.serializers import EvaluationSerializer


# Create your views here.


class EvaluationViewSet(ViewSet):

    @staticmethod
    def create(request):

        serializer = EvaluationSerializer(data=request.data)

        if not serializer.is_valid():
            raise NotAcceptable()

        if serializer.is_valid():
            serializer.save()

        return Response({"success":"created"}, status=status.HTTP_201_CREATED)



    @staticmethod
    def list(request):
        evaluation = Evaluation.objects.all()

        serializer = EvaluationSerializer(evaluation, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)

    @staticmethod
    def retrieve(request, pk):

        try:
            evaluation = Evaluation.objects.get(pk=pk)
        except Evaluation.DoesNotExist:
            raise NotFound()

        serializer = EvaluationSerializer(evaluation)

        return Response(serializer.data, status=status.HTTP_200_OK)

    @staticmethod
    def partial_update(request, pk):
        try:
            evaluation = Evaluation.objects.get(pk=pk)
        except Evaluation.DoesNotExist:
            raise NotFound()

        serializer = EvaluationSerializer(evaluation, data=request.data, partial=True)

        if not serializer.is_valid():
            raise NotAcceptable()

        if serializer.is_valid():
            serializer.save()

        return Response({"success": "User updated"}, status=status.HTTP_201_CREATED)

    @staticmethod
    def destroy(request,pk):
        try:
            evaluation = Evaluation.objects.get(pk=pk)
        except Evaluation.DoesNotExist:
            raise NotFound()


        evaluation.delete()


        return Response({"success":"User deleted"}, status=status.HTTP_200_OK)
