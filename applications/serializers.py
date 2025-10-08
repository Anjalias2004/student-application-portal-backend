from rest_framework import serializers
from .models import Application

class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ['id', 'full_name', 'email', 'phone_number', 'course_applied', 'submitted_at']
        read_only_fields = ['id', 'submitted_at']