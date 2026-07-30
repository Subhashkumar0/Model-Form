from django.shortcuts import render
from app.models import *
from django.http import HttpResponse
from app.forms import *

# Create your views here.


def insert_topic_mf(request):
    ETMFO = TopicMF()
    d = {'ETMFO':ETMFO}

    if request.method=='POST':
        TMFDO = TopicMF(request.POST)

        if TMFDO.is_valid():
            TMFDO.save()
            return HttpResponse('Created')
        else:
            return HttpResponse('Invalid')
    return render(request,'insert_topic_mf.html',d)

def insert_webpage_mf(request):
    EWMFO = WebpageMF()
    d = {'EWMFO':EWMFO}

    if request.method=='POST':
        WMFDO = WebpageMF(request.POST)

        if WMFDO.is_valid():
            WMFDO.save()
            return HttpResponse('Created')
        else:
            return HttpResponse('Invalid')
    return render(request,'insert_webpage_mf.html',d)

def insert_accessrecord_mf(request):
    EAMFO = AccessrecordMF()
    d = {'EAMFO':EAMFO}

    if request.method=='POST':
        AMFDO = AccessrecordMF(request.POST)

        if AMFDO.is_valid():
            AMFDO.save()

            return HttpResponse('Created')
        else:
            return HttpResponse('Invalid')
    return render(request,'insert_accessrecord_mf.html',d)