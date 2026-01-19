from django.urls import path
from .import views
urlpatterns = [
  
  #student path
  path('signup/student/',views.student_signup,name='student_signup'),
  path('dashboard/student/',views.student_dashboard,name='student_dashboard'),
  
  #organizer path
  path('signup/organizer/',views.organizer_signup,name='organizer_signup'),
  path("dashboard/organizer/",views.organizer_dashboard,name='organizer_dashboard'),

  #common path
  path('login/',views.custom_login,name='custom_login'),
  path('logout/',views.custom_logout,name='custom_logout'),

   # Logo logout redirect
    path('logo-logout/', views.logo_logout_redirect, name='logo_logout'),
 
]
