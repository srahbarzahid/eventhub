from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):#The User model (default or custom) exists to represent real people who interact with your website.this allow to have login,authentication in django and role based acesss
    #add roles-student,organizer,admin
    is_student=models.BooleanField(default=False)
    is_organizer=models.BooleanField(default=False)
    is_admin=models.BooleanField(default=False)

    # 🔑 CRITICAL: New field for Admin approval status
    is_organizer_active=models.BooleanField(default=False)

    def __str__(self):
        return self.username