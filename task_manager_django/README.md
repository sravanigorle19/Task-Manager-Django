# Task Manager Web App — Django + REST API

A full-stack task management web application built with Django backend, RESTful API (Django REST Framework), and a responsive HTML/CSS/JS frontend.

## Features
- User authentication (login/logout/session management)
- Full CRUD operations — Create, Read, Update, Delete tasks
- Task priority levels: High / Medium / Low
- Task status tracking: Pending / In Progress / Done
- Dashboard with live statistics
- RESTful API endpoints for all task operations
- SQLite (easy local dev) — swap to MySQL/PostgreSQL in production

## Tech Stack
- **Backend:** Python, Django 4.2, Django REST Framework
- **Frontend:** HTML5, CSS3, JavaScript
- **Database:** SQLite (dev) / MySQL or PostgreSQL (prod)
- **Tools:** Git, Postman (API testing)

## REST API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks/` | List all tasks |
| POST | `/api/tasks/` | Create a task |
| GET | `/api/tasks/{id}/` | Get task detail |
| PUT | `/api/tasks/{id}/` | Update task |
| DELETE | `/api/tasks/{id}/` | Delete task |
| GET | `/api/stats/` | Get task statistics |

## How to Run
```bash
# 1. Clone the repo
git clone https://github.com/sravanigorle19/task-manager-django.git
cd task-manager-django

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run migrations
python manage.py migrate

# 4. Create superuser
python manage.py createsuperuser

# 5. Start server
python manage.py runserver

# 6. Open browser
# App: http://127.0.0.1:8000/
# API: http://127.0.0.1:8000/api/tasks/
# Admin: http://127.0.0.1:8000/admin/
```

## Author
Gorle Sravani | [LinkedIn](https://www.linkedin.com/in/sravanigorle19) | [GitHub](https://github.com/sravanigorle19)
