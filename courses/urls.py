from . import views
from django.urls import path
urlpatterns=[
    path("",views.course_list,name='course_list')
]