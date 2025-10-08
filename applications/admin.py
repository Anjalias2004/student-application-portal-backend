from django.contrib import admin
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'course_applied', 'submitted_at']
    list_filter = ['course_applied', 'submitted_at']
    search_fields = ['full_name', 'email', 'phone_number']
    readonly_fields = ['submitted_at']