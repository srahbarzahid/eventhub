from django.shortcuts import render,redirect
from django.contrib.auth import login,logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import StudentSignUpForm, OrganizerSignUpForm
from events.models import Event
from datetime import date
from events.models import EventRegistration
from django.contrib.auth.views import LoginView
from django.contrib import messages


# Create your views here.



def student_signup(request):
 if request.method == 'POST':
  form=StudentSignUpForm(request.POST)
  if form.is_valid():
   user=form.save()  #calls the save function written in forms.py and return the instance of customUser model to the variable user and using this variable we login to the session 
   login(request,user)
   return redirect('student_dashboard')
 else:
   form=StudentSignUpForm()
 return render(request,'users/signup.html',{'form':form})



class CustomLoginView(LoginView):
    template_name = 'users/login.html'

    def form_valid(self, form):
        user = form.get_user() 

        # Check 1: Is the user an organizer?
        if user.is_organizer:
            # Check 2: Has the organizer been activated?
            if not user.is_organizer_active: 
                messages.error(self.request, "Your organizer account is pending approval by the administration.")

                # Prevent login and show the form again with the error message
                return self.form_invalid(form) 

        # If not an organizer, or if the organizer is active, proceed with standard login
        return super().form_valid(form)





# def organizer_signup(request):
#   if request.method == 'POST':
#     form=OrganizerSignUpForm(request.POST)
#     if form.is_valid():
#       user=form.save()
#       login(request,user)
#       return redirect('organizer_dashboard')
#   else:
#       form=OrganizerSignUpForm()
#   return render(request,'users/organizer_signup.html',{'form':form})


def organizer_signup(request):
    if request.method == 'POST':
        form = OrganizerSignUpForm(request.POST)
        if form.is_valid():
            # 1. Save the user (the form must set is_organizer=True and is_organizer_active=False)
            form.save() 
            
            # 2. 🔑 CRITICAL CHANGE: DO NOT log the user in immediately
            
            # 3. Add a message confirming pending status
            messages.success(request, 'Successfully registered! Your account is now pending administrative approval.')
            
            # 4. Redirect to the login page (or a pending status page)
            return redirect('custom_login') 
        
    else:
        form = OrganizerSignUpForm()
        
    return render(request, 'users/organizer_signup.html', {'form': form})





def custom_login(request):  #request is an HttpRequest object that contains information about the incoming request (GET or POST, submitted form data, user info, etc.).
 if request.method == 'POST':
  form=AuthenticationForm(request,data=request.POST) #the form becomes bound form,as it is filled with user input,ready to validate
  if form.is_valid():
    login(request,form.get_user()) #this gives user object(the user ex:rabee123 in database) and logged in and create a session for this user.
    user=form.get_user() # stores same user obj so,we can check their role.

    if user.is_organizer:
      return redirect('organizer_dashboard')
    elif user.is_student:
      return redirect('student_dashboard')
 else:
     form= AuthenticationForm()
 return render(request,'users/login.html',{'form':form}) #here the key is one used in template and second one is the form obj that you created in the view(studentSignUpForm)

    

def custom_logout(request):
 logout(request) #a django function that log out user
 return redirect('home')

@login_required #known as py decorator and this ensures that only loggedin user can access it
def student_dashboard(request):
    # 🔑 CRITICAL CHANGE: Query EventRegistration directly
    # Fetch all *upcoming* registrations for the current user,
    # and use select_related to efficiently get the linked Event data.
    
    # Note: We filter by Event__date >= today to only show upcoming events
    registered_events = EventRegistration.objects.filter(
        student=request.user,
        event__date__gte=date.today() 
    ).select_related('event').order_by('event__date', 'event__time')
    
    context = {
        # The list now contains EventRegistration objects, which include the 'attended' field
        # and allow access to event details via registration.event
        'registrations': registered_events, 
    }
    return render(request, 'users/student_dashboard.html', context)


@login_required
def organizer_dashboard(request):
  events = Event.objects.filter(organizer=request.user).order_by('-date', '-time')
  context = {
        'events': events, # Pass the fetched list to the template
    }
  return render(request,'users/organizer_dashboard.html',context)

def logo_logout_redirect(request):
    """
    Logs out the current user and redirects to home page.
    """
    logout(request)  # Logs out the user
    return redirect('home')  # Redirect to home page
