from django.shortcuts import render,HttpResponse,redirect
from .form import CustomsUserForm
from django.contrib.auth import authenticate, login,logout

# Create your views here.
def register(request):
    form = CustomsUserForm()
    if request.method =="POST":
        form = CustomsUserForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("User register successfully")
    return render(request,"auth/register.html",{"form":form})

def login_view(request):
  if request.method =="POST":
   username = request.POST.get("username")
   password = request.POST.get("password")
   user = authenticate(request,username= username,password = password )
   print(user)
   if user is not None:
        login(request,user)
        return redirect("/auth/dashboard")
   return HttpResponse("User Login unsuccessfully")
  return render(request,'auth/login.html')

def dashboard(requst):
 return render(requst,'product/dashboard.html')

def logout_view(req):
 
     logout(req)
     return redirect("/auth/dashboard")