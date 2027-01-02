from . import views
from django.urls import path
urlpatterns=[
    path("",views.course_list,name='course_list'),
    path('create/', views.create_course, name='create_course'),
    path('edit/<int:course_id>/',views.edit_course,name='edit_course'),
    # path('delete/<int:course_id>/',views.delete_course,name='delete_course'),

]