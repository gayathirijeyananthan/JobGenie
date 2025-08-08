from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

def home(request):
    """Home page view"""
    context = {
        'title': 'Home - Smart Job Assistant',
        'features': [
            {
                'icon': 'fas fa-file-alt',
                'title': 'Resume Builder',
                'description': 'Create professional resumes with our easy-to-use builder or upload existing ones.'
            },
            {
                'icon': 'fas fa-search',
                'title': 'Job Recommendations',
                'description': 'Get personalized job recommendations based on your skills and experience.'
            },
            {
                'icon': 'fas fa-comments',
                'title': 'Interview Prep',
                'description': 'Prepare for interviews with industry-specific questions and tips.'
            },
            {
                'icon': 'fas fa-chart-line',
                'title': 'Career Insights',
                'description': 'Track your job search progress and get valuable career insights.'
            }
        ]
    }
    return render(request, 'resume_assistant/home.html', context)

@login_required
def dashboard(request):
    """User dashboard view"""
    context = {
        'title': 'Dashboard - Smart Job Assistant',
        'stats': {
            'resumes_created': 0,
            'jobs_applied': 0,
            'interviews_prepared': 0,
            'profile_completion': 75
        }
    }
    return render(request, 'resume_assistant/dashboard.html', context)

def resume_builder(request):
    """Resume builder view"""
    context = {
        'title': 'Resume Builder - Smart Job Assistant'
    }
    return render(request, 'resume_assistant/resume_builder.html', context)

def job_search(request):
    """Job search view"""
    context = {
        'title': 'Job Search - Smart Job Assistant',
        'jobs': []  # Will be populated with actual job data
    }
    return render(request, 'resume_assistant/job_search.html', context)

def interview_prep(request):
    """Interview preparation view"""
    context = {
        'title': 'Interview Preparation - Smart Job Assistant',
        'categories': [
            'General',
            'Technical',
            'Behavioral',
            'Leadership',
            'Problem Solving'
        ]
    }
    return render(request, 'resume_assistant/interview_prep.html', context)

@login_required
def profile(request):
    """User profile view"""
    context = {
        'title': 'Profile - Smart Job Assistant'
    }
    return render(request, 'resume_assistant/profile.html', context)

def login_view(request):
    """Login view"""
    context = {
        'title': 'Login - Smart Job Assistant'
    }
    return render(request, 'resume_assistant/login.html', context)

def register_view(request):
    """Registration view"""
    context = {
        'title': 'Register - Smart Job Assistant'
    }
    return render(request, 'resume_assistant/register.html', context)

def logout_view(request):
    """Logout view"""
    # This will be handled by Django's built-in logout
    return redirect('home')

# API Views for AJAX requests
@csrf_exempt
@require_http_methods(["POST"])
def upload_resume(request):
    """Handle resume file upload"""
    try:
        # This will be implemented with actual file handling
        return JsonResponse({
            'success': True,
            'message': 'Resume uploaded successfully'
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': str(e)
        }, status=400)

@require_http_methods(["GET"])
def search_jobs(request):
    """Search jobs API"""
    query = request.GET.get('q', '')
    location = request.GET.get('location', '')
    
    # This will be implemented with actual job search logic
    jobs = []
    
    return JsonResponse({
        'success': True,
        'jobs': jobs
    })

@require_http_methods(["GET"])
def get_interview_questions(request):
    """Get interview questions by category"""
    category = request.GET.get('category', 'general')
    
    # This will be implemented with actual question database
    questions = []
    
    return JsonResponse({
        'success': True,
        'questions': questions
    })
