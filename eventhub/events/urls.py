from django.urls import path
from . import views

urlpatterns = [
    # Organizer Event Management (CRUD)
    # path('organizer/list/', views.organizer_event_list, name='event_list'),
    
    path('organizer/new/', views.event_create, name='event_create'),
    path('organizer/edit/<int:pk>/', views.event_update, name='event_update'),
    path('organizer/delete/<int:pk>/', views.event_delete, name='event_delete'),

    path('', views.event_list_public, name='event_list_public'),
    # Event Registration (NEW)
    path('register/<int:event_pk>/', views.toggle_event_registration, name='toggle_registration'),

    # 🔑 NEW: Participant List View (Day 9)
    path('<int:event_pk>/participants/', views.participant_list, name='participant_list'),


    # 🔑 NEW: Event Detail View (Day 11)
    path('<int:event_pk>/', views.event_detail_public, name='event_detail_public'),

    # 🔑 NEW: Attendance Toggle View (Day 10)
    # This URL targets the EventRegistration PK, not the Event PK
    path('attendance/<int:registration_pk>/toggle/', views.toggle_attendance, name='toggle_attendance'),

]