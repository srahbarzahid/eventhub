from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.urls import reverse
from .models import Event,EventRegistration
from .forms import EventForm
from datetime import date
from django.db import IntegrityError # 🔑 NEW IMPORT for handling database constraints
from django.contrib import messages # 🔑 NEW IMPORT for status messages

def is_organizer(user):
    return user.is_organizer # if the current logged user has is_organizer attrubute ,it returns true

#List Events
# @login_required
# @user_passes_test(is_organizer)# a decorator to check the return value(t,f) of function is_organizer
# def organizer_event_list(request):
#     events = Event.objects.filter(organizer=request.user).order_by('-date','-time') #-date means decresing order(newest first)
#     return render(request,'events/organizer_dashboard_events.html',{'events':events}) #second one is the actual bag of list of events that organizer created



# Create Event
@login_required
@user_passes_test(is_organizer)
def event_create(request):
    if request.method=="POST":
        form=EventForm(request.POST)
        if form.is_valid():
            event=form.save(commit=False)#here event is a instance of Event Model 
            event.organizer=request.user
            event.save()
            return redirect('organizer_dashboard')
    else:
        form=EventForm()
    return render(request,'events/event_form.html',{'form':form,'title':'Create new Event'})# use dict to send multiple variabled from view to template

#uodate Event
@login_required
@user_passes_test(is_organizer)
def event_update(request,pk):#pk here refers to primaykey(comes from url)

    event=get_object_or_404(Event,pk=pk,organizer=request.user)#404 showing when conditon becomes false

    if request.method=="POST":
        form=EventForm(request.POST,instance=event)
        if form.is_valid():
            form.save()
            return redirect('organizer_dashboard')
    else:
        form=EventForm(instance=event)
    return render(request, 'events/event_form.html', {'form': form, 'title': 'Edit Event'})


#delete Event
@login_required
@user_passes_test(is_organizer)
def event_delete(request,pk):
    event = get_object_or_404(Event, pk=pk, organizer=request.user)
    
    if request.method == 'POST':
        event.delete()
        return redirect('organizer_dashboard')
        
    return render(request, 'events/event_confirm_delete.html', {'event': event})
    #POST request happens when the user confirms deletion (submits the delete form).
    #GET request happens when the user first opens the delete confirmation page.



def event_list_public(request):
    today = date.today()
    events=Event.objects.filter(is_active=True,date__gte=today).order_by('date','time')

    registered_event_ids=[]

    if request.user.is_authenticated and request.user.is_student:
         # Fetch a simple list of IDs of events the current student is registered for
        registered_event_ids = EventRegistration.objects.filter(student=request.user).values_list('event_id', flat=True) # flat returns a simple list of values like [1, 5, 9]
     
    context={
          'events':events,
          'registered_event_ids':registered_event_ids
    }
    return render(request,'events/event_list_public.html',context)



@login_required
def toggle_event_registration(request, event_pk):
    """ Handles registering/unregistering a student for an event. """
    
    # Security check: Only students should be able to register
    if not request.user.is_student:
        messages.error(request, "Only students can register for events.")
        return redirect('event_list_public')

    event = get_object_or_404(Event, pk=event_pk, is_active=True)
    
    # Check if the student is already registered for this event
    registration = EventRegistration.objects.filter(
        student=request.user, 
        event=event
    ).first()

    if registration:
        # If record exists (already registered), DELETE it (Unregister)
        registration.delete()
        messages.success(request, f"Successfully unregistered from {event.title}.")
    else:
        # If record doesn't exist, CREATE it (Register)
        try:
            EventRegistration.objects.create(student=request.user, event=event)
            messages.success(request, f"Successfully registered for {event.title}!")
        except IntegrityError:
            # Catches the unique_together constraint as a fallback
            messages.error(request, f"A registration record for {event.title} already exists.")

    # Redirect back to the public list page
    return redirect('event_list_public')



@login_required
def participant_list(request, event_pk):
    """ Displays a list of all students registered for a specific event. """
    
    # 1. Get the Event object
    event = get_object_or_404(Event, pk=event_pk)
    
    # 2. Security Check: Only the event creator (organizer) can view the list
    if request.user != event.organizer:
        messages.error(request, "You are not authorized to view participants for this event.")
        return redirect('organizer_dashboard') # Redirect to their main management area
        
    # 3. Fetch the registrations linked to this event
    # Using event.registrations.select_related('student') is efficient
    registrations = event.registrations.select_related('student').all().order_by('-registered_on')
    
    context = {
        'event': event,
        'registrations': registrations,
        'participant_count': registrations.count(),
    }
    return render(request, 'events/participant_list.html', context)




@login_required
def toggle_attendance(request, registration_pk):
    """ Toggles the 'attended' status of a specific EventRegistration record. """
    
    # 1. Get the specific registration record
    registration = get_object_or_404(EventRegistration, pk=registration_pk)
    
    event = registration.event
    
    # 2. Security Check: Only the event organizer can change attendance
    if request.user != event.organizer:
        messages.error(request, "You are not authorized to track attendance for this event.")
        # Redirect back to the participant list, which will fail the auth check
        return redirect('participant_list', event_pk=event.pk)
    
    # 3. Toggle the boolean field
    registration.attended = not registration.attended # Flips True to False, or False to True
    registration.save()
    
    # 4. Success message based on the new status
    if registration.attended:
        messages.success(request, f"Attendance marked for {registration.student.username}.")
    else:
        messages.info(request, f"Attendance unmarked for {registration.student.username}.")

    # 5. Redirect back to the participant list for the same event
    return redirect('participant_list', event_pk=event.pk)




def event_detail_public(request, event_pk):
    """ Displays details for a single event and the registration status for the logged-in student. """
    
    # 1. Get the Event object
    event = get_object_or_404(Event, pk=event_pk)
    
    # 2. Check Registration Status (Only if a user is logged in)
    is_registered = False
    
    if request.user.is_authenticated and request.user.is_student:
        # Check if a registration record exists for this specific user and event
        is_registered = EventRegistration.objects.filter(
            student=request.user,
            event=event
        ).exists()
    
    context = {
        'event': event,
        'is_registered': is_registered, # Used to decide which button to show
    }
    return render(request, 'events/event_detail_public.html', context)