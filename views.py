from django.shortcuts import render
from .models import Locomotive

def index(request):
    locos = Locomotive.objects.all()
    return render(request, 'locomotives/index.html', {
        'locomotives': locos,
        'student_name': 'Сухецький Василь'
    })