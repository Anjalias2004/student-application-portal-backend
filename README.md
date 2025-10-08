Student Application Portal – Backend

This is the Django backend for the Student Application Portal project.
It handles storing and managing student applications, provides API endpoints, and connects with the frontend dashboard.

Features

Django REST Framework-based API

PostgreSQL database integration

Admin panel for managing applications

API for frontend and automation workflows (n8n)

⚙️ Setup Instructions
1. Clone the project
git clone <your-repo-link>
cd student_portal

2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate  # (Windows)

3. Install dependencies
pip install -r requirements.txt

4. Configure PostgreSQL Database

Open student_portal/settings.py and make sure your database section looks like this:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'student_applications',
        'USER': 'appuser',
        'PASSWORD': 'appuser123',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

5. Run migrations
python manage.py makemigrations
python manage.py migrate

6. Create a superuser
python manage.py createsuperuser

7. Run the server
python manage.py runserver


The backend runs at:
 http://127.0.0.1:8000

 API Endpoints
Endpoint	Method	Description
/api/applications/	GET	Get all student applications
/api/applications/	POST	Submit a new application
 Connect with Frontend (Next.js)

Make sure both servers are running:

Django Backend: http://127.0.0.1:8000

Next.js Frontend: http://localhost:3000

In your Next.js frontend code, use the backend API base URL when fetching data, for example:

const response = await fetch('http://127.0.0.1:8000/api/applications/');
const data = await response.json();


The frontend will now display real-time data from your Django backend.

 Connect with n8n (Automation)

Using n8n, create a Webhook node (POST method) in n8n and set its URL in Django to send application data automatically to  automation workflow.

Tech Stack

Python 3.12+

Django 5.2

Django REST Framework

PostgreSQL

n8n (optional automation)
