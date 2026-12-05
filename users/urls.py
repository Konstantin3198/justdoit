from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='index'),
    path('signup/',views.sign_up,name='signup'),
    path('login/',views.log_in,name="login"),
    path('logout/',views.log_out,name='logout'),
    path('dashboard/edit-account/',views.edit_account,name='edit-account'),
    path('dashboard/edit-password/',views.edit_password,name="edit-password"),
    path('dashboard/form-delete/',views.form_delete,name='form-delete'),
    path('dashboard/delete-account/',views.delete_account,name='delete-account')
]
