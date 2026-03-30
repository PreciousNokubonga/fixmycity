from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Report
from alerts.models import ServiceAlert

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('/dashboard/')
        else:
            return render(request, 'reports/login.html', {'error': 'Invalid username or password'})
    return render(request, 'reports/login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        
        if password != password2:
            return render(request, 'reports/register.html', {'error': 'Passwords do not match'})
        
        if User.objects.filter(username=username).exists():
            return render(request, 'reports/register.html', {'error': 'Username already exists'})
        
        user = User.objects.create_user(username=username, email=email, password=password)
        user.first_name = request.POST.get('first_name', '')
        user.last_name = request.POST.get('last_name', '')
        user.save()
        
        login(request, user)
        return redirect('/dashboard/')
    
    return render(request, 'reports/register.html')

def logout_view(request):
    logout(request)
    return redirect('/login/')

def landing_page(request):
    return render(request, 'reports/landing.html')

def report_list(request):
    reports = Report.objects.all().order_by('-created_at')
    context = {
        'reports': reports,
        'total_reports': Report.objects.count(),
        'pending_reports': Report.objects.filter(status='received').count(),
        'in_progress_reports': Report.objects.filter(status='in_progress').count(),
        'completed_reports': Report.objects.filter(status='completed').count(),
    }
    return render(request, 'reports/report_list.html', context)

def submit_report(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        location = request.POST.get('location')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        
        Report.objects.create(
            category=category,
            location=location,
            description=description,
            image=image,
            status='received'
        )
        return redirect('/my-reports/')
    
    return render(request, 'reports/report_form.html')

def my_reports(request):
    reports = Report.objects.all().order_by('-created_at')
    return render(request, 'reports/my_reports.html', {'reports': reports})

def alert_list(request):
    alerts = ServiceAlert.objects.all().order_by('date')
    return render(request, 'alerts/alert_list.html', {'alerts': alerts})