# School Management API

A RESTful API built with Django and Django REST Framework for managing schools, user authentication, permissions, and school documents.

## Technologies

- Python 3.11
- Django 5.2
- Django REST Framework
- PostgreSQL
- Simple JWT
- Docker and Docker Compose
- Bruno for API testing

## Features

- User registration and authentication
- JWT access and refresh tokens
- Role-based permissions (ADMIN and USER)
- School CRUD operations
- School document uploads
- Document file validation (maximum 10 MB)
- Dockerized application and PostgreSQL database

## Project Structure

```text
school-management-django/
├── accounts/
├── schools/
├── config/
├── media/
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Configuration

### 1. Clone the repository

```bash
git clone https://github.com/hayder30/school-management-django.git
cd school-management-django
```

### 2. Configure environment variables

Copy `.env.example` to `.env` and update the values:

```env
SECRET_KEY=your-secret-key
DEBUG=True

DB_NAME=school_db
DB_USER=school_user
DB_PASSWORD=your-database-password
DB_HOST=db
DB_PORT=5432
```

Never commit your real `.env` file.

### 3. Start the application with Docker

```bash
docker compose up --build -d
```

The application will be available at:

- API: http://localhost:8000/
- Django Admin: http://localhost:8000/admin/

### 4. Create an administrator

```bash
docker compose exec web python manage.py createsuperuser
```

Assign the appropriate ADMIN role to the administrator account if it is not assigned automatically.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Register a user |
| POST | `/api/auth/login/` | Obtain JWT tokens |
| POST | `/api/auth/refresh/` | Refresh access token |
| POST | `/api/auth/logout/` | Logout |
| GET | `/api/auth/me/` | Current user |
| GET | `/api/schools/` | List schools |
| POST | `/api/schools/` | Create a school |
| GET | `/api/schools/{id}/` | Retrieve a school |
| PUT | `/api/schools/{id}/` | Update a school |
| PATCH | `/api/schools/{id}/` | Partially update a school |
| DELETE | `/api/schools/{id}/` | Delete a school |
| POST | `/api/documents/` | Upload a document |

Protected endpoints require a JWT access token.

Use the following authorization header:

```text
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Permissions

- ADMIN: Can manage schools and upload documents.
- USER: Has access according to the configured user permissions.
- Unauthenticated users cannot access protected endpoints.

## Run Tests

```bash
docker compose exec web python manage.py test accounts schools -v 2
```

## Useful Docker Commands

Start containers:

```bash
docker compose up -d
```

Stop containers:

```bash
docker compose down
```

View logs:

```bash
docker compose logs -f
```

Check running containers:

```bash
docker compose ps
```

## Author

Hayder Ettoussi