from django.db import models
from account.models import User

class Company(models.Model):

    name = models.CharField(max_length=255, null=True, blank=True)
    website = models.URLField(null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    logo = models.ImageField(upload_to='company_logos/', null=True, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE,related_name='company')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name