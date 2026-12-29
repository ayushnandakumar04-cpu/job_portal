from django.db import models
from account.models import User
from company.models import Company
# Create your models here.
class Job_post(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)
    requirement = models.TextField(null=True, blank=True)
    salary = models.PositiveIntegerField()
    notice_period = models.CharField(max_length=100)
    created_by = models.ForeignKey(User,on_delete=models.CASCADE,related_name='created_job_posts')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title

   