from django.urls import path
from . import views

app_name = 'resume_assistant'

urlpatterns = [
    # Main pages
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    
    # Resume functionality
    path('resume-builder/', views.resume_builder, name='resume_builder'),
    
    # Job search functionality
    path('job-search/', views.job_search, name='job_search'),
    
    # Interview preparation
    path('interview-prep/', views.interview_prep, name='interview_prep'),
    
    # Authentication
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    
    # API endpoints
    path('api/upload-resume/', views.upload_resume, name='upload_resume'),
    path('api/search-jobs/', views.search_jobs, name='search_jobs'),
    path('api/interview-questions/', views.get_interview_questions, name='get_interview_questions'),
]
