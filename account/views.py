from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework import authentication,permissions
from rest_framework_simplejwt.authentication import JWTAuthentication
from account.serializers import UserSerializer
from account.models import User
from account.models import EmployeeProfile
from account.serializers import EmployeeProfileSerilizer
from account.models import JobSeekerProfile
from account.serializers import JobSeekerSerializer
from account.permissions import IsJob

class EmployeeRegisterView(APIView):

    def post(self,request):
        form_data = request.data
        serializer = UserSerializer(data=form_data)
        if serializer.is_valid():
            cleaned_data = serializer.validated_data
            instance = User.objects.create_user(**cleaned_data,role="Employer")
            serializer = UserSerializer(instance)
            return Response(data=serializer.data)
        else:
          return Response(data=serializer.errors)

class JobSeekerRegisterView(APIView):

    def post(self,request):
        form_data = request.data
        serializer = UserSerializer(data=form_data)
        if serializer.is_valid():
            cleaned_data = serializer.validated_data
            instance = User.objects.create_user(**cleaned_data,role="job_seeker")
            serializer = UserSerializer(instance)
            return Response(data=serializer.data)
        else:
          return Response(data=serializer.errors)

class EmployeeProfileUpdateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated,IsJob]

    def put(self,request):

       form_data = request.data
       employee_object = EmployeeProfile.objects.get(employee=request.user)
       serializer = EmployeeProfileSerilizer(data=form_data,instance=employee_object)
       if serializer.is_valid():
           serializer.save()
           return Response(data=serializer.data)
       else: 
        return Response(data=serializer.errors)

class JobSeekerProfileUpdateView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated,IsJob]

    def put(self,request):

       form_data = request.data
       job_seeker_ob = JobSeekerProfile.objects.get(job_seeker=request.user)
       serializer = JobSeekerSerializer(data=form_data,instance=job_seeker_ob)
       if serializer.is_valid():
           serializer.save()
           return Response (data=serializer.data)
       else:
         return Response(data=serializer.errors)