from django.shortcuts import render
from rest_framework import views, generics, status
from django.http import JsonResponse
from product.serializers import DashSerializers

# Create your views here.
class DashBoard(generics.GenericAPIView):
    serializer_class = DashSerializers  
    def get(self, request):
        data={
            "product":"Available",
        }
        return JsonResponse(data)
    def post(self, request):
        sumitted_data = request.data
        print(sumitted_data)
        return JasonResponse({"message":"data received successfully"})