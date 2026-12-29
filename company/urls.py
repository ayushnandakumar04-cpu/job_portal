from django.urls import path

from company.views import CompanyListCreateView
from company.views import CompanyRetrieveUpdateDeleteView

urlpatterns = [

    path('add/',CompanyListCreateView.as_view()),
    path('add/<int:pk>/',CompanyRetrieveUpdateDeleteView.as_view())
    
]