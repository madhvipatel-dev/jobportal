from django.urls import path
from . import views

urlpatterns = [

    # API URLs
    path('api/companies/', views.CompanyListCreateView.as_view()),
    path('api/companies/<int:pk>/', views.CompanyDetailView.as_view()),

    # Template URLs
    path('create/', views.create_job),
    path('', views.job_list),
    path('detail/<int:id>/', views.job_detail),
]