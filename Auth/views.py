from rest_framework import status
from rest_framework.exceptions import NotAcceptable, NotFound
from rest_framework.response import Response
from rest_framework.viewsets import ViewSet

from Auth.models import User
from Auth.serializers import UserSerializer


# Create your views here.


class UserViewSet(ViewSet):

    @staticmethod
    def create(request):

        serializer = UserSerializer(data=request.data)

        if not serializer.is_valid():
            raise NotAcceptable()

        if serializer.is_valid():
            serializer.save()

        return Response({"success": "User created"}, status=status.HTTP_201_CREATED)

    @staticmethod
    def list(request):

        users = User.objects.exclude(is_superuser=True)

        serializer = UserSerializer(users, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)

    @staticmethod
    def retrieve(request, pk):

        try:
            user = User.objects.get(pk)
        except User.DoesNotExist:
            raise NotFound()

        serializer = UserSerializer(user)

        return Response(serializer.data, status=status.HTTP_200_OK)

    @staticmethod
    def partial_update(request, pk):

        try:
            user = User.objects.get(pk)
        except User.DoesNotExist:
            raise NotFound()

        serializer = UserSerializer(user, data=request.data, partial=True)

        if not serializer.is_valid():
            raise NotAcceptable()

        if serializer.is_valid():
            serializer.save()

        return Response(serializer.data, status=status.HTTP_201_CREATED)


    @staticmethod
    def destroy(request, pk):

        try:
            user = User.objects.get(pk)
        except User.DoesNotExist:
            raise NotFound()

        user.delete()

        return Response({"success":"User eliminated"}, status=status.HTTP_200_OK)