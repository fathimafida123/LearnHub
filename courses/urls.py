from . import views
from django.urls import path
urlpatterns=[
    path("",views.course_list,name='course_list'),
    path('create/', views.create_course, name='create_course'),

]