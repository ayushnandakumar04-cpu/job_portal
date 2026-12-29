from django.shortcuts import render

from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.authentication import TokenAuthentication
from rest_framework import permissions

from company.serializers import CompanySerializer
from company.models import Company
from company.permissions import IsOwner

class CompanyListCreateView(ListCreateAPIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = CompanySerializer

    queryset = Company.objects.all()

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class CompanyRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsOwner]

    serializer_class = CompanySerializer

    queryset = Company.objects.all()