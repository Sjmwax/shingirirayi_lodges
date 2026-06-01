from django.urls import path
from . import views

app_name = 'lodges'

urlpatterns = [
    path('', views.home, name='home'),
    path('branches/', views.branches_list, name='branches'),
    path('branches/<int:pk>/', views.branch_detail, name='branch_detail'),
    path('book/', views.booking_create, name='book'),
]
