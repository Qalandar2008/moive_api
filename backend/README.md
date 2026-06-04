# Movie Catalog Backend API

Production-ready Django REST Framework backend for movie catalog application.

## Features

- **JWT Authentication**: Secure authentication with access and refresh tokens
- **RESTful API**: Movies and Categories endpoints with full CRUD operations
- **Advanced Filtering**: Filter, search, and order movies
- **Pagination**: PageNumberPagination for efficient data loading
- **Admin Panel**: Django admin for content management
- **PostgreSQL Database**: Production-grade database
- **CORS Support**: Configured for frontend integration
- **Render Deployment**: Ready for deployment on Render

## Tech Stack

- Python 3.11+
- Django 4.2
- Django REST Framework 3.14
- PostgreSQL
- JWT Authentication (djangorestframework-simplejwt)

## Project Structure

```
backend/
├── config/                 # Project configuration
│   ├── settings.py        # Django settings
│   ├── urls.py           # Main URL configuration
│   ├── wsgi.py           # WSGI configuration
│   └── asgi.py           # ASGI configuration
├── apps/                  # Django applications
│   ├── movies/           # Movies app
│   ├── categories/       # Categories app
│   └── accounts/         # Authentication app
├── manage.py             # Django management script
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variables example
├── build.sh             # Render build script
└── render.yaml          # Render deployment configuration
```

## Installation

### 1. Clone the repository and navigate to backend directory

```bash
cd backend
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

```bash
cp .env.example .env
# Edit .env file with your configuration
```

### 5. Set up PostgreSQL database

Create a PostgreSQL database and update `.env` with credentials:

```env
DB_NAME=movie_catalog
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 6. Run migrations

```bash
python manage.py migrate
```

### 7. Create superuser

```bash
python manage.py createsuperuser
```

### 8. Run development server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Authentication

- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login and get JWT tokens
- `POST /api/auth/refresh/` - Refresh access token
- `GET /api/auth/profile/` - Get user profile (requires auth)
- `PUT /api/auth/profile/` - Update user profile (requires auth)

### Categories

- `GET /api/categories/` - List all categories
- `GET /api/categories/{id}/` - Get category details

### Movies

- `GET /api/movies/` - List movies (with pagination)
- `GET /api/movies/{id}/` - Get movie details
- `POST /api/movies/` - Create movie (admin only)
- `PUT /api/movies/{id}/` - Update movie (admin only)
- `DELETE /api/movies/{id}/` - Delete movie (admin only)

### Query Parameters for Movies

- `?category=sci-fi` - Filter by category slug
- `?search=interstellar` - Search in title, description, director
- `?ordering=rating` - Order by field (use `-rating` for descending)
- `?page=2` - Pagination page number

### Example Response

```json
{
  "id": 1,
  "category": {
    "id": 1,
    "name": "Sci-Fi",
    "slug": "sci-fi",
    "description": "Science Fiction movies"
  },
  "title": "Interstellar",
  "year": 2014,
  "director": "Christopher Nolan",
  "rating": "8.7",
  "duration": 169,
  "country": "USA",
  "poster_url": "https://example.com/poster.jpg",
  "description": "A team of explorers travel through a wormhole in space...",
  "highlight": "Mind-bending sci-fi masterpiece"
}
```

## Authentication Usage

### 1. Register a new user

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "securepassword123",
    "password2": "securepassword123"
  }'
```

### 2. Login to get tokens

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "securepassword123"
  }'
```

Response:
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### 3. Use access token in requests

```bash
curl -X GET http://localhost:8000/api/movies/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc..."
```

### 4. Refresh access token when expired

```bash
curl -X POST http://localhost:8000/api/auth/refresh/ \
  -H "Content-Type: application/json" \
  -d '{
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }'
```

## Admin Panel

Access the admin panel at `http://localhost:8000/admin/`

Login with your superuser credentials to:
- Add/edit/delete movies
- Add/edit/delete categories
- Manage users

## Deployment to Render

### 1. Prepare for deployment

- Make sure `render.yaml` and `build.sh` are in your backend directory
- Commit all changes to git

### 2. Create Render account

- Sign up at [render.com](https://render.com)

### 3. Create new Web Service

- Connect your GitHub repository
- Render will automatically detect `render.yaml`
- Or manually configure:
  - Build Command: `./build.sh`
  - Start Command: `gunicorn config.wsgi:application`

### 4. Set environment variables

In Render dashboard, add:
- `SECRET_KEY` - Django secret key (auto-generated)
- `DEBUG` - Set to `False`
- `ALLOWED_HOSTS` - Add your Render URL
- `CORS_ALLOWED_ORIGINS` - Add your frontend URL

### 5. Create PostgreSQL database

- Create a PostgreSQL database in Render
- Connect it to your web service
- `DATABASE_URL` will be automatically provided

### 6. Deploy

- Render will automatically build and deploy
- Migrations will run via `build.sh`

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key | Required |
| `DEBUG` | Debug mode | `False` |
| `ALLOWED_HOSTS` | Allowed hosts (comma-separated) | `localhost,127.0.0.1` |
| `DB_NAME` | Database name | `movie_catalog` |
| `DB_USER` | Database user | `postgres` |
| `DB_PASSWORD` | Database password | Required |
| `DB_HOST` | Database host | `localhost` |
| `DB_PORT` | Database port | `5432` |
| `CORS_ALLOWED_ORIGINS` | CORS allowed origins | `http://localhost:3000` |

## Development

### Run tests

```bash
python manage.py test
```

### Create migrations after model changes

```bash
python manage.py makemigrations
python manage.py migrate
```

### Collect static files

```bash
python manage.py collectstatic
```

## Security Features

- JWT authentication for all endpoints
- Password validation (min 8 characters)
- CORS configuration
- HTTPS redirect in production
- HSTS enabled
- Secure cookies in production
- SQL injection protection (Django ORM)
- XSS protection

## Support

For issues and questions, please open an issue in the repository.

## License

MIT License
