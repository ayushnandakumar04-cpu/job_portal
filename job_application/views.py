from django.shortcuts import render,get_object_or_404
from rest_framework import permissions
from job_application.permissions import IsApply
from job_post.models import Job_post
from job_application.models import Job_Application
from rest_framework.generics import RetrieveUpdateDestroyAPIView
from job_application.serializers import JobApplySerializer
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.views import APIView
from rest_framework.response import Response
# Create your views here.

class JobApplicationListCreateView(APIView):
     
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def post(self,request,pk=None):

        apply_id = pk
        apply_object = get_object_or_404(Job_post,id=apply_id)
        form_data = request.data
        serializer_instance = JobApplySerializer(data=form_data)
        if serializer_instance.is_valid():
            serializer_instance.save(created_by=request.user,job=apply_object)
            return Response(data=serializer_instance.data)
        return Response(data=serializer_instance.errors)


class ApplicationRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsApply]
    serializer_class = JobApplySerializer
    queryset = Job_Application.objects.all()