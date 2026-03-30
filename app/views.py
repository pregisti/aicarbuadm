from django.shortcuts import render
#from . import metrics
import json
from django.contrib.auth.decorators import login_required


@login_required(login_url='login')
def home(request):

    context = {

    }
    return render(request, 'home.html', context)