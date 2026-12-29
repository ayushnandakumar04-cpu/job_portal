from django.urls import path

from job_application.views import JobApplicationListCreateView
from job_application.views import ApplicationRetrieveUpdateDeleteView

urlpatterns = [

    path('<int:pk>/apply/',JobApplicationListCreateView.as_view()),
    path('apply/<int:pk>/',ApplicationRetrieveUpdateDeleteView.as_view()),
]