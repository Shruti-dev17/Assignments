from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework.decorators import APIView
from .models import blog_model
from rest_framework.permissions import IsAuthenticated
from .serializers import post_serial
from .permissions import blog_permit
from rest_framework import filters
from .filters import filter_post
from django_filters.rest_framework import DjangoFilterBackend
# Create your views here.


class post(ModelViewSet):
    permission_classes=[IsAuthenticated,blog_permit]
    queryset=blog_model.objects.all()
    serializer_class=post_serial
    filter_backends=[filters.SearchFilter,DjangoFilterBackend,filters.OrderingFilter]
    search_fields=['Title','body']
    filterset_class= filter_post
    ordering_fields=['id']

    def get_queryset(self):
        return blog_model.objects.filter(created_by=self.request.user)