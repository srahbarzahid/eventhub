# users/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
# Import the NotRegistered exception we need to handle
from django.contrib.admin.sites import NotRegistered 
from .models import CustomUser

# --- FIX: Wrap unregister in a try/except block ---
try:
    # Try to unregister the default CustomUser admin if it exists
    admin.site.unregister(CustomUser)
except NotRegistered:
    # If it's not registered (which causes the error), safely ignore it
    pass
# ----------------------------------------------------

class CustomUserAdmin(UserAdmin):
    # Fieldsets for editing an existing user
    fieldsets = UserAdmin.fieldsets + (
        ('Organizer Status', {'fields': ('is_organizer', 'is_organizer_active')}),
        ('Student Status', {'fields': ('is_student',)}),
    )
    
    # Fieldsets for adding a new user
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('is_organizer', 'is_organizer_active', 'is_student')}),
    )

    # Columns in the main admin list view
    list_display = ('username', 'email', 'is_organizer', 'is_organizer_active', 'is_student', 'is_staff')
    
    # Filters in the sidebar
    list_filter = ('is_organizer', 'is_organizer_active', 'is_student', 'is_staff', 'is_superuser')

# Final step: Register your model with your custom Admin class
admin.site.register(CustomUser, CustomUserAdmin)






























# # users/admin.py

# from django.contrib import admin
# from django.contrib.auth.admin import UserAdmin
# from .models import CustomUser

# class CustomUserAdmin(UserAdmin):
#     # 🔑 ADD to the list display for an overview table
#     list_display = ('username', 'email', 'is_organizer', 'is_organizer_active', 'is_student', 'is_staff')

#     # 🔑 ADD to the filter sidebar to quickly find pending organizers
#     list_filter = ('is_organizer', 'is_organizer_active', 'is_student', 'is_staff')

#     # Add the activation field to the edit form for manual approval
#     fieldsets = UserAdmin.fieldsets + (
#         ('Organizer Status', {'fields': ('is_organizer', 'is_organizer_active')}),
#         ('Student Status', {'fields': ('is_student',)}),
#     )

# admin.site.unregister(CustomUser)
# admin.site.register(CustomUser, CustomUserAdmin)
