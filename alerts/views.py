from django.shortcuts import render
from .models import ServiceAlert

def alert_list(request):
    alerts = ServiceAlert.objects.all().order_by('date')
    return render(request, 'alerts/alert_list.html', {'alerts': alerts})