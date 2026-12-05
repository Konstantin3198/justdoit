from django.http import HttpRequest,HttpResponse
from django.shortcuts import render,redirect
from django.contrib.auth import login,authenticate,logout, decorators, update_session_auth_hash
from users.models import User
from django.db import IntegrityError, transaction
from .validators import UserValidator, FileValidator
from django.core.exceptions import ValidationError, RequestDataTooBig, TooManyFilesSent
from django.http.multipartparser import MultiPartParserError
from django.views.decorators.http import require_POST
from uuid import uuid4
# Create your views here.

def index(request:HttpRequest)->HttpResponse:  
   print(request.user)
   if(request.user.is_authenticated):
      return redirect('/dashboard/tasks/')
   return render(request,'users/index.html',{})


def sign_up(request:HttpRequest)->HttpResponse:
   if request.method == "POST":
      user=UserValidator(request.POST)
      if not(user.is_valid(username=True,email=True,password=True)):
         return render(request,'users/sign_up.html',{'errors':user.errors})
      try:
         new_user=User.objects.create_user(username=user.username,email=user.email,password=user.password) 
      except IntegrityError as e:
         error_msg=str(e.__cause__)
         errors={}
         if "user.username" in error_msg:
            errors['username']="This username already exists."
         if "user.email" in error_msg:
            errors['email']="This email already exists."
         else:
            errors['unkown']="Unknown error occured.Try later."
         return render(request,'users/sign_up.html',{'errors':errors})
      else:
         login(request,new_user)
         return redirect('/dashboard/tasks')
   return render(request,'users/sign_up.html',{})


def log_in(request:HttpRequest)->HttpResponse:
   if request.method == 'POST':
     email=request.POST.get('email','')
     password=request.POST.get('password','')

     auth_user=authenticate(request,email=email,password=password)
     
     if auth_user is None:
        return render(request,'users/login.html',{'error':'The credentials are invalid!'})
     login(request,auth_user)
     return redirect(f'/dashboard/tasks')
   return render(request,'users/login.html',{})


@decorators.login_required(login_url='/login/')
def log_out(request:HttpRequest)->HttpResponse:
   if request.user.is_authenticated and request.method == 'POST':
     logout(request)
   return redirect('/')


@decorators.login_required(login_url='/login/')
def edit_account(request:HttpRequest)->HttpResponse: 
   user=request.user
   
   if request.method == 'POST': 
     try:
       file = request.FILES.get('user_pic')
     except (MultiPartParserError, RequestDataTooBig, TooManyFilesSent, OSError):
        return render(request,'users/edit_account.html',{'errors':{'file':'Invalid or oversized request.'}})
     if file is not None:
       user_pic=FileValidator(file)
      
       if not(user_pic.is_valid()):
         return render(request,'users/edit_account.html',{'errors':user_pic.errors})
 
       if user.user_img:
          user.user_img.delete(save=False)
       
       
       user_pic.validated_file.name=f"{user.id}_{uuid4().hex[0:6]}.{user_pic.validated_ext}"
       user.user_img=user_pic.validated_file
       
     data=UserValidator(request.POST)
     if not(data.is_valid(username=True,email=True,password=False)):
        return render(request,'users/edit_account.html',{'errors':data.errors})
     try: 
        user.username=data.validated_data['username']
        user.email=data.validated_data['email']
        user.full_clean(exclude=['password'])    
     except ValidationError as e:
        if 'username'in e.message_dict:
           data.errors['username']="This username is already in use."
        if 'email' in e.message_dict:
           data.errors['email']="This email is already in use."
        return render(request,'users/edit_account.html',{'errors':data.errors})
     else:
        user.save(update_fields=['username','email','user_img'])
        return redirect('/dashboard/tasks/')
           
   return render(request,'users/edit_account.html',{'user':user})

 
@decorators.login_required(login_url='/login/')
def edit_password(request:HttpRequest)->HttpResponse:
   current_password=request.POST.get('current_password','')
   user=request.user
   
   if not(request.user.check_password(current_password)):
      return render(request,'users/edit_account.html',{'errors':{'current_password':"It doesn't match."}})
   new_password=UserValidator(request.POST)
   if not(new_password.is_valid(username=False,email=False,password=True)):
      return render(request,'users/edit_account.html',{'errors':new_password.errors})
      
   user.set_password(new_password.validated_data['password'])
      
   user.save(update_fields=['password'])
   update_session_auth_hash(request,user)

   return redirect('/dashboard/tasks/')

@decorators.login_required(login_url='/login/')
def form_delete(request:HttpRequest)->HttpResponse:
   return render(request,'users/form_delete.html',{})


@decorators.login_required(login_url='/login/')
@require_POST
def delete_account(request:HttpRequest)->HttpResponse:
   user=request.user
   password=request.POST.get('password','')
   if not(user.check_password(password)):
      return render(request,'users/form_delete.html',{"error":"The password is incorrect."})
   with transaction.atomic():
     logout(request)
     user.delete()
   return redirect('/')
      
   
