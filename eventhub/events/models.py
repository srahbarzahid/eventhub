from django.db import models
from django.conf import settings # Used to reference the AUTH_USER_MODEL

# Create your models here.

class Event(models.Model):# organizer-The name of the field in Event model (column in DB)
    organizer = models.ForeignKey( #here event table is linked to CustomUser Table,many-one relationship
        settings.AUTH_USER_MODEL,#a string reference to your  Customuser model in settings.py
        on_delete=models.CASCADE, #If the user is deleted, delete their events
        related_name='events_created', # It allows you to access all events created by a user:
        limit_choices_to={'is_organizer':True} # Restrict choices in Admin/Forms

    )
    title=models.CharField(max_length=200)
    date=models.DateField()
    time=models.TimeField()
    venue=models.CharField(max_length=150)
    description=models.TextField()
    is_active=models.BooleanField(default=True)

    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['date','time']




class EventRegistration(models.Model):
    event=models.ForeignKey('Event',on_delete=models.CASCADE,related_name='registrations')#linked to event model and create a event_id column as default from evnt table(primary key)
    
    student=models.ForeignKey(
        settings.AUTH_USER_MODEL,#linked to USer model and create a student_id column as default from student table(primary key)
        on_delete=models.CASCADE,related_name='registered_events',
        limit_choices_to={'is_student':True})
    
    registered_on=models.DateTimeField(auto_now_add=True)
    attended = models.BooleanField(default=False)

    class Meta:
        # 🔑 CRITICAL: Ensures a student can only register for the same event once
        unique_together = ('event', 'student') 
        ordering = ['registered_on']
    
    def __str__(self):
        return f"{self.student.username} registered for {self.event.title}"
    



    