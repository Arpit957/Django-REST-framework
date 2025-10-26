from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class HelloWorldView(APIView):
    def get(self,request, *args, **kwargs):
        data = {
            'username':'admin',
            "message": "Hello!",
        }
        return Response(data)