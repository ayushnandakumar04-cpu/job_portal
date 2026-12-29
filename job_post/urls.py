from django.urls import path

from job_post.views import JobListCreateView
from job_post.views import JobRetrieveUpdateDeleteView

urlpatterns = [

     path('add/',JobListCreateView.as_view()),
     path('add/<int:pk>/',JobRetrieveUpdateDeleteView.as_view()),
    
]