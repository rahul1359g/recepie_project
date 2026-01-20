from django.urls import path
from . import views

urlpatterns=[
    path('',views.reciepes,name='receipies'),
    path('delete_receipe/<id>',views.delete_raceipe,name="delete_receipe"),
    path('login/',views.login_page,name='login'),
    path('register/',views.register,name='register'),
    path('logout_page/',views.logout_page,name='logout_page'),
    path('Recycle/',views.Recycle,name='recycle'),

]