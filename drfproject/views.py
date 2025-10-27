from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drfproject.serializers import StudentSerializer
from drfproject.models import Student

class HelloWorldView(APIView):
    def get(self,request, *args, **kwargs):
        data = {
            'username':'admin',
            "message": "Hello!",
        }
        return Response(data)
    
    def post(self, request, *args, **kwargs):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)