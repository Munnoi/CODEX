from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.status import (
    HTTP_201_CREATED,
    HTTP_400_BAD_REQUEST
)
from rest_framework.response import Response

from .serializers import RegisterSerializer

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    "message": "User registered successfully",
                    "user": serializer.data
                },
                status=HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=HTTP_400_BAD_REQUEST
        ) 

class HomePage(APIView):
    def get(self, request):
        return Response("Hello, World!") 