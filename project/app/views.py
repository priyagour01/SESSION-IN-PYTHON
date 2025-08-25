from django.shortcuts import render ,redirect,HttpResponse
from django.urls import reverse
from django.db.models import Q

from urllib.parse import urlencode
# from.models import student,Query
from.models import *
# Create your views here.

def landing(req):
    return render(req,'landing.html')

def register(req):
    if req.method =='POST':
        n=req.POST.get('name')
        e=req.POST.get('email')
        c=req.POST.get('contact')
        p=req.POST.get('passw')
        cp=req.POST.get('c_passw')
        # i=req.FILES.get('imagw')
        # d=req.FILES.get('document')
        
        req.session['name']=n
        req.session['email']=e
        req.session['contact']=c
        req.session['passw']=p
        req.session['c_passw']=cp
        # req.session['image']=i
        # req.session['document']=d
        # return render(req ,'landing.html')
        return render(req,'login.html')
    return render(req,'landing.html',{'register':'register'})

def login(req):
    if req.method=='POST':
        e=req.POST.get('email',)
        p=req.POST.get('passw')
        e1 = req.session.get('email')
        p1 = req.session.get('passw')
        print(e,p,e1,p1)
        if e==e1 and p==p1:
            return render(req,'userdashboard.html')
        else:
            return render(req,'landing.html',{'register':'register'})
    return render(req,'login.html')
def logout(req):
    req.session.flush()
    return render(req, 'logout.html')   
   

def userdashboard(req):
    return render(req , 'userdashboard.html')

def logout(request):
    request.session.flush()
    return redirect('landing')
