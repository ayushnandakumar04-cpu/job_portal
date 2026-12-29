from django.shortcuts import render

from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.authentication import TokenAuthentication
from rest_framework import permissions

from job_post.serializers import JobSerializer
from job_post.models import Job_post
from job_post.permissions import IsJob

class JobListCreateView(ListCreateAPIView):

     authentication_classes = [TokenAuthentication]
     permission_classes = [permissions.IsAuthenticated]

     serializer_class = JobSerializer

     queryset = Job_post.objects.all()

     def perform_create(self, serializer):
         serializer.save(created_by=self.request.user)


class JobRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

     authentication_classes = [TokenAuthentication]
     permission_classes = [permissions.IsAuthenticated,IsJob]

     serializer_class = JobSerializer

     queryset = Job_post.objects.all()