from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication
from .models import Application
from .serializers import ApplicationSerializer
import requests
import os

class CsrfExemptSessionAuthentication(SessionAuthentication):
    def enforce_csrf(self, request):
        return

class ApplicationViewSet(viewsets.ModelViewSet):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer
    authentication_classes = (CsrfExemptSessionAuthentication,)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Send to n8n webhook
        self.send_to_n8n(serializer.data)
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
    
    def send_to_n8n(self, application_data):
        """Send application data to n8n webhook"""
        n8n_url = os.getenv('N8N_WEBHOOK_URL')
        if n8n_url:
            try:
                response = requests.post(n8n_url, json=application_data, timeout=5)
                print(f"n8n webhook response: {response.status_code}")
            except Exception as e:
                print(f"Error sending to n8n: {str(e)}")