from django.shortcuts import render,redirect
from . models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.


@login_required(login_url="/login/")
def reciepes(request):
    if request.method=='POST':
        name=request.POST.get('receipe_name')
        desc=request.POST.get('receipe_description')
        img=request.FILES.get('receipe_image')
        Receipe.objects.create(receipe_name=name,receipe_description=desc,receipe_image=img)
        return redirect('receipies')
    queryset = Receipe.objects.all()
    return render(request,'receipes.html',{'receipes':queryset})


def delete_raceipe(request,id):
    a=Receipe.objects.get(id=id)
    b=HistoryReceipe.objects.create(receipe_name=a.receipe_name, receipe_description=a. receipe_description,receipe_image=a.receipe_image)
    if Receipe.objects.filter(id=id).exists():
        Receipe.objects.get(id=id).delete()
    return redirect('receipies')


def Recycle(request):
    c=HistoryReceipe.objects.all()
    return render(request,'recycle.html',{'data':c})


def login_page(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        if not User.objects.filter(username=username).exists():
            messages.error(request,'Invalid Username')
            return redirect('/login/')

        user=authenticate(username=username,password=password)
        if user is None:
            messages.error(request,'Invalid password')
            return redirect('/login/')
        else:
            login(request , user)
            return redirect('receipies')
        
    return render(request,'login.html')


def register(request):
    if request.method=="POST":
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        username=request.POST['username']
        password=request.POST['password']

        user=User.objects.filter(username=username)

        if user.exists():
            messages.info(request,'Username already taken')
            return redirect('/register/')

        user=User.objects.create(
            first_name=first_name,
            last_name=last_name,
            username=username
        )
        user.set_password(password)
        user.save()
        messages.info(request,'Account create Successfully')
        return redirect('/register/')
    return render(request,'register.html')


def logout_page(request):
    logout(request)
    return redirect('/login/')





