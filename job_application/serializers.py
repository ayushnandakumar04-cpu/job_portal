from rest_framework import serializers
from job_application.models import Job_Application

class JobApplySerializer(serializers.ModelSerializer):
    class Meta:
        model=Job_Application
        fields="__all__"
        read_only_fields=["id","created_at","updated_at","created_by","job"]
