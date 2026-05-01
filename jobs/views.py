from django.shortcuts import render, get_object_or_404, redirect
from .models import Company, JobPost

from rest_framework import generics
from .serializers import CompanySerializer


# ---------------- API Views ----------------

# List all companies + Create company
class CompanyListCreateView(generics.ListCreateAPIView):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer


# Retrieve + Update company
class CompanyDetailView(generics.RetrieveUpdateAPIView):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer


# ---------------- Django Template Views ----------------

# Create Job Post
def create_job(request):
    companies = Company.objects.all()

    if request.method == "POST":
        title = request.POST['title']
        description = request.POST['description']
        location = request.POST['location']
        salary = request.POST['salary']
        company_id = request.POST['company']

        company = Company.objects.get(id=company_id)

        JobPost.objects.create(
            title=title,
            description=description,
            location=location,
            salary=salary,
            company=company
        )

        return redirect('/jobs/')

    return render(request, 'create_job.html', {'companies': companies})


# List Jobs + Filter by Company
def job_list(request):
    companies = Company.objects.all()
    jobs = JobPost.objects.all()

    company_id = request.GET.get('company')

    if company_id:
        jobs = jobs.filter(company_id=company_id)

    return render(request, 'job_list.html', {
        'jobs': jobs,
        'companies': companies
    })


# Job Details
def job_detail(request, id):
    job = get_object_or_404(JobPost, id=id)

    return render(request, 'job_detail.html', {'job': job})