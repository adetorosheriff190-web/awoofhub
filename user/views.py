from django.shortcuts import render, get_object_or_404
from rest_framework import views, generics, status
from django.http import JsonResponse
from user.serializers import HomeSerializers, UserSerializers
from user.models import User
from rest_framework.response import Response
from utils.pagination import CustomPagination
# Create your views here.
class HomeView(generics.GenericAPIView):
    serializer_class = HomeSerializers
    pagination_class = CustomPagination
    def get(self, request):
        data={
            "message": "This endpoint returned data"
            "user"
        }
        return JsonResponse(data)
    def post(self, request):
        serializer = self.serialzer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        sumitted_data = request.data
        print(sumitted_data)
        return JsonResponse({"message": "Data resolved successfully"})

class UserSerializers (generics.GenericAPIView):
    serializer_class = UserSerializers
    

    def get_queryset(self):
        all_users = User.objects.all().order_by("-created_at")
        return all_users


    def get(self, request):
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.serializer_class(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.serializer_class(queryset, many=True)
    def post (self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data, status=201)

class SingleUserView(generics.GenericAPIView):
    serializer_class = UserSerializers
    def get_queryset(self):
        User_id = self.kwargs["User_id"]
        User = get_object_or_404(User, id=User_id)
        return User
    def get(self, request, Product_id):
        queryset = self.get_queryset()
        serializer = self.serializer_class(queryset)
        return Response(data=serializer.data, status=200)
    def patch(self, request, User_id):
        query = self.get_queryset()
        serializer = self.serializer_class(instance=queryset, data=request.Data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data, status=200)
    def delete(self, request, User_id):
        queryset = self.get_queryset()
        queryset.delete()
        return Response(status=204)