from rest_framework import serializers
from job_post.models import Job_post

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model=Job_post
        fields="__all__"
        read_only_fields=["id","created_by","created_at","updated_at"]