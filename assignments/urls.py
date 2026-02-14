from django.urls import path
from . import views

urlpatterns = [
    path('', views.submit_assignment, name='submit_assignment'),
    path('list/', views.assignment_list, name='assignment_list'),
]
