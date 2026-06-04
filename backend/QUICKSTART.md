# Tezkor Boshlash (Quick Start)

## 1. O'rnatish

```bash
cd backend

# Virtual environment yaratish
python -m venv venv

# Aktivlashtirish (Windows)
venv\Scripts\activate

# Aktivlashtirish (Mac/Linux)
source venv/bin/activate

# Dependencies o'rnatish
pip install -r requirements.txt
```

## 2. Database Sozlash

PostgreSQL o'rnating va database yarating:

```sql
CREATE DATABASE movie_catalog;
CREATE USER movie_catalog_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE movie_catalog TO movie_catalog_user;
```

## 3. Environment Variables

`.env` fayl yarating:

```bash
cp .env.example .env
```

`.env` faylni tahrirlang:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=movie_catalog
DB_USER=movie_catalog_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

## 4. Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## 5. Superuser Yaratish

```bash
python manage.py createsuperuser
```

## 6. Serverni Ishga Tushirish

```bash
python manage.py runserver
```

API: http://localhost:8000
Admin: http://localhost:8000/admin

## 7. Test Ma'lumotlar Qo'shish

Admin panelga kiring va:
1. Kategoriyalar qo'shing (Sci-Fi, Action, Drama, etc.)
2. Filmlar qo'shing

Yoki Django shell orqali:

```bash
python manage.py shell
```

```python
from apps.categories.models import Category
from apps.movies.models import Movie

# Kategoriya yaratish
scifi = Category.objects.create(
    name="Sci-Fi",
    slug="sci-fi",
    description="Science Fiction movies"
)

# Film yaratish
Movie.objects.create(
    category=scifi,
    title="Interstellar",
    year=2014,
    director="Christopher Nolan",
    rating=8.7,
    duration=169,
    country="USA",
    poster_url="https://image.tmdb.org/t/p/w500/example.jpg",
    description="A team of explorers travel through a wormhole...",
    highlight="Mind-bending sci-fi masterpiece"
)
```

## 8. API Test

Boshqa terminal ochib:

```bash
python test_api.py
```

Yoki Postman/Insomnia da test qiling.

## 9. Frontend bilan Ulash

Frontend `.env` faylida:

```env
REACT_APP_API_URL=http://localhost:8000/api
```

Frontend kodida:

```javascript
const API_URL = process.env.REACT_APP_API_URL;

// Login
const login = async (username, password) => {
  const response = await fetch(`${API_URL}/auth/login/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username, password })
  });
  const data = await response.json();
  localStorage.setItem('access_token', data.access);
  return data;
};

// Get movies
const getMovies = async () => {
  const token = localStorage.getItem('access_token');
  const response = await fetch(`${API_URL}/movies/`, {
    headers: { 'Authorization': `Bearer ${token}` }
  });
  return response.json();
};
```

## Tez-tez Beriladigan Savollar

**Q: Migrations xatosi chiqadi?**
A: Database yaratilganligini va user huquqlari to'g'riligini tekshiring.

**Q: CORS xatosi?**
A: `CORS_ALLOWED_ORIGINS` da frontend URL borligini tekshiring.

**Q: Token ishlamayapti?**
A: Token muddati tugagan bo'lishi mumkin. Refresh token dan yangi access token oling.

**Q: Admin panelda static fayllar yuklanmayapti?**
A: `python manage.py collectstatic` bajaring.

## Foydali Buyruqlar

```bash
# Migrations yaratish
python manage.py makemigrations

# Migrations qo'llash
python manage.py migrate

# Superuser yaratish
python manage.py createsuperuser

# Server ishga tushirish
python manage.py runserver

# Shell ochish
python manage.py shell

# Static fayllar to'plash
python manage.py collectstatic

# Testlarni ishga tushirish
python manage.py test

# Database reset (barcha ma'lumotlarni o'chiradi!)
python manage.py flush
```
