from django.urls import path
from . import views

urlpatterns = [
   path('register/', views.Register.as_view(), name='register'),
   path('' , views.LoginView.as_view() , name='login'),
   path('dashboard_admin/' , views.Dashboard.as_view() , name='dashboard1'),
   path('dashboard/',views.Dashboardd.as_view() , name='dashboard2')

]
