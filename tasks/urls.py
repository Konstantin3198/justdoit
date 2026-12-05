from django.urls import path
from . import views
 
urlpatterns = [
    path('tasks/',views.index,name='index'),
    path('tasks/search/',views.search_task,name="search-task"),
    path('tasks/create/',views.task_form,name="create-task_form"),
    path('tasks/create/upload/',views.create_task,name='create-task'),
    path('tasks/<int:id>/delete/',views.delete_task,name="delete-task"),
    path('tasks/<int:id>/edit/',views.task_form,name='edit-task_form'),
    path('tasks/<int:id>/edit/upload/',views.edit_task,name='edit-task'),
    path('tasks/edit-iscompleted/',views.edit_isCompleted,name='edit-iscompleted')
]
