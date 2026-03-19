from django.urls import path
from . import views

urlpatterns = [
    path('', views.employee_list, name='employee_list'),
    path('add/', views.add_employee, name='add_employee'),
    path('remove/<int:pk>/', views.remove_employee, name='remove_employee'),
    path('promote/<int:pk>/', views.promote_employee, name='promote_employee'),
]
