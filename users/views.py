from django.contrib.auth import authenticate,login,logout
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib import messages


# Create your views here.
#def register(request):
    #return HttpResponse("User Register page")
#def userlogin(request):
    #return HttpResponse("User Login page")
# def userlogout(request):
#     return redirect('users:userlogin')
from django.views import View
from users.forms import SignupForm
from users.forms import LoginForm
class Userlogout(View):
    def get(self,request):
            logout(request)
            return redirect('users:userlogin')

# def register(request):
#     return render(request, 'register.html')

class Register(View):
    def get(self,request):
             form_instance = SignupForm()
             context = {'form':form_instance}
             return render(request, 'register.html', context)
    def post(self,request):
        form_instance = SignupForm(request.POST, request.FILES)

        if form_instance.is_valid():
                form_instance.save()
                return redirect('users:userlogin')
# def userlogin(request):
#     return render(request, 'userlogin.html')

class Userlogin(View):
    def get(self,request):
            form_instance = LoginForm()
            context = {'form':form_instance}
            return render(request, 'userlogin.html', context)
    def post(self,request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request,user)
                return redirect('books:home')
            else:
                messages.error(request, 'Username or Password is incorrect')
                return redirect('users:userlogin')