from django.shortcuts import render,redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
from .validators import TaskValidator
from tasks.models import Task
from django.forms.models import model_to_dict
import datetime, json
from django.utils import timezone
from django.views.decorators.http import require_POST
# Create your views here.


@login_required(login_url='/login/')
def index(request:HttpRequest)->HttpResponse:
  categories=['important','work','home','personal']
  utc_offset=TaskValidator.get_utc_offset(request.COOKIES.get('current_utc','0'))
  utc_offset= utc_offset if utc_offset is not None else 0
  category=request.GET.get('category')
  tasks=None
  if (category is not None and category in categories):
    if category != 'important':
      tasks=request.user.task_set.filter(category=category).values()
    else:
      tasks=request.user.task_set.filter(is_important=True).values()
  else:  
    tasks=request.user.task_set.all().values()
    
  request.session['indices']={
    "all":0,
    "important":0,
    "home":0,
    "work":0,
    "personal":0
  }
  if tasks:
    for task in tasks:
      request.session['indices']['all']+=1
      task['starts_at']=task['starts_at'] + datetime.timedelta(hours=utc_offset)
      if task['category'] == 'home':
        request.session['indices']['home']+=1
      if task['category'] == 'work':
        request.session['indices']['work']+=1
      if task['category'] == 'personal':
        request.session['indices']['personal']+=1
      if task['is_important']:
        request.session['indices']['important']+=1
  current_date=timezone.now()+datetime.timedelta(hours=utc_offset)
  return render(request,'tasks/index.html',{'tasks':tasks,'current_date':current_date})



@login_required(login_url='/login/')
def search_task(request:HttpRequest)->HttpResponse:
  current_user=request.user
  utc_offset=TaskValidator.get_utc_offset(request.COOKIES.get('current_utc','0'))
  utc_offset= utc_offset if utc_offset is not None else 0
  current_date=timezone.now()+datetime.timedelta(hours=utc_offset)
  search_text=request.GET.get('query','')
  
  if(search_text):
    tasks=current_user.task_set.filter(description__icontains=search_text).values()
    for task in tasks:
      task['starts_at']=task['starts_at']+datetime.timedelta(hours=utc_offset)
    return render(request,'tasks/index.html',{'tasks':tasks,'current_date':current_date})
  return redirect('/dashboard/tasks/')
 


@login_required(login_url='/login/')
def task_form(request:HttpRequest,id=None)->HttpResponse:
  utc_offset=TaskValidator.get_utc_offset(request.COOKIES.get('current_utc','0'))
  utc_offset= utc_offset if utc_offset is not None else 0
  
  if id is not None:
    task=get_object_or_404(Task,id=id,user=request.user)
    task_dict=model_to_dict(task)
    task_dict['id']=task.id
    task_dict['starts_at']=(task_dict['starts_at']+datetime.timedelta(hours=utc_offset)).strftime('%Y-%m-%dT%H:%M')
    return render(request,'tasks/task_form.html',{'task':task_dict})
  
  description=request.POST.get('description','')
  return render(request,'tasks/task_form.html',{'task':{'description':description}})


@login_required(login_url='/login/')
@require_POST
def create_task(request:HttpRequest)->HttpResponse:
  task_validation=TaskValidator(request.POST) 
  current_utc=request.COOKIES.get('current_utc','0')

  if not(task_validation.is_valid(current_utc=current_utc)):
    return render(request,'tasks/task_form.html',{'errors':task_validation.errors})
  
  data=task_validation.validated_data
  user=request.user
  
  if(user.is_authenticated):
    user.task_set.create(
      description=data['description'],
      starts_at=data['starts_at'],
      category=data['category'],
      is_important=data['is_important']
    ) 
  return redirect('/dashboard/tasks/')


@login_required(login_url='/login/')
@require_POST
def edit_task(request:HttpRequest,id:str):
  task_validation=TaskValidator(request.POST) 
  current_utc=request.COOKIES.get('current_utc','0')
  
  task=get_object_or_404(Task,id=id,user=request.user)

  if not(task_validation.is_valid(current_utc=current_utc)):
    return render(request,'tasks/task_form.html',{'errors':task_validation.errors})
   
  task.description=task_validation.validated_data['description']
  task.category=task_validation.validated_data['category']
  task.is_important=task_validation.validated_data['is_important']
  task.starts_at=task_validation.validated_data['starts_at']
  task.save(update_fields=['description','category','is_important','starts_at'])
  
  return redirect('/dashboard/tasks/')



@login_required(login_url='/login/')
def edit_isCompleted(request:HttpRequest)->HttpResponse:
  user=request.user
  try:
    data=json.loads(request.body)
    task_id=data.get('id','')
    checked=data.get('checked','')
    task=get_object_or_404(Task,id=task_id,user=user)
    
    task.is_completed=checked
    task.save(update_fields=['is_completed'])
  except json.JSONDecodeError,TypeError:
    return JsonResponse( {"status": "error", "message": "Invalid JSON"}, status=400)
  
  return JsonResponse({"status":'ok',"id":task.id,"checked":task.is_completed},status=200)



@login_required(login_url='/login/')
@require_POST
def delete_task(request:HttpRequest,id:str)->HttpResponse:
  task=get_object_or_404(Task,id=id,user=request.user)
  task.delete()
  return redirect('/dashboard/tasks/')