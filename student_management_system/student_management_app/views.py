from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render

from django.contrib.auth import login,logout
from django.contrib.auth import authenticate
from student_management_app.EmailBackend import EmailBackend



# Create your views here.
def showDemoPage(request):
    return render(request, 'demo.html')

def showLoginPage(request):
    return render(request, 'login_page.html')

def doLogin(request):
    if request.method != "POST":
        return HttpResponse("<h2>Method Not Allowed</h2>")
    else:
        user = EmailBackend.authenticate(request, username =request.POST.get("email"),password= request.POST.get("password") )
        if user!=None:
            login(request, user)
            return HttpResponse("Email: "+request.POST.get("email")+" Password: "+request.POST.get("password") )
        else:
            return HttpResponse("Invalid Login")
        
def getUserDetails(request):
    if request.user.is_authenticated:
        return HttpResponse(
            f"User: {request.user.email} | User Type: {request.user.user_type}"
        )
    else:
        return HttpResponse("Please Login First")
    

def logout_user(request):
    logout(request)
    return HttpResponseRedirect("/")