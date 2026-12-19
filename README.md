# EventHub – Event Management System

A Django-based Event Management System built with Django REST Framework (DRF). This project provides REST API endpoints for managing events, categories, and attendees.

## Features

- Custom User Model
- Event Management
- Category Management
- Attendee Registration
- REST API CRUD Operations
- Django ORM Optimization
- Postman API Testing

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Postman
- Git & GitHub

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Jayso2942002/eventhub.git
cd eventhub
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/events/` | List events |
| POST | `/api/events/` | Create event |
| GET | `/api/events/{id}/` | Retrieve event |
| PUT | `/api/events/{id}/` | Update event |
| PATCH | `/api/events/{id}/` | Partial update |
| DELETE | `/api/events/{id}/` | Delete event |
| GET | `/api/categories/` | List categories |
| GET | `/api/attendees/` | List attendees |

## API Testing

API endpoints were tested using Postman.

## Author

Jay So

## Repository

https://github.com/Jayso2942002/eventhub
