# Movie Catalog API Documentation

Base URL: `https://your-api-url.onrender.com`

## Authentication

Barcha endpointlar (register va login dan tashqari) JWT authentication talab qiladi.

### Headers
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

---

## Authentication Endpoints

### 1. Register User

**POST** `/api/auth/register/`

Yangi foydalanuvchi ro'yxatdan o'tkazish.

**Request Body:**
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepassword123",
  "password2": "securepassword123",
  "first_name": "John",
  "last_name": "Doe"
}
```

**Response (201 Created):**
```json
{
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com"
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  },
  "message": "User registered successfully"
}
```

---

### 2. Login

**POST** `/api/auth/login/`

Foydalanuvchi tizimga kirish va JWT tokenlar olish.

**Request Body:**
```json
{
  "username": "john_doe",
  "password": "securepassword123"
}
```

**Response (200 OK):**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Errors:**
- `401 Unauthorized`: Noto'g'ri login ma'lumotlari

---

### 3. Refresh Token

**POST** `/api/auth/refresh/`

Access token muddati tugaganda yangi access token olish.

**Request Body:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Response (200 OK):**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

---

### 4. Get Profile

**GET** `/api/auth/profile/`

Joriy foydalanuvchi profilini olish.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "date_joined": "2024-01-15T10:30:00Z"
}
```

---

### 5. Update Profile

**PUT** `/api/auth/profile/`

Foydalanuvchi profilini yangilash.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "first_name": "John",
  "last_name": "Smith",
  "email": "john.smith@example.com"
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john.smith@example.com",
  "first_name": "John",
  "last_name": "Smith",
  "date_joined": "2024-01-15T10:30:00Z"
}
```

---

## Categories Endpoints

### 6. List Categories

**GET** `/api/categories/`

Barcha kategoriyalar ro'yxatini olish.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "Sci-Fi",
    "slug": "sci-fi",
    "description": "Science Fiction movies exploring future technology and space"
  },
  {
    "id": 2,
    "name": "Action",
    "slug": "action",
    "description": "High-energy action movies with thrilling sequences"
  }
]
```

---

### 7. Get Category Detail

**GET** `/api/categories/{id}/`

Bitta kategoriya haqida batafsil ma'lumot.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "Sci-Fi",
  "slug": "sci-fi",
  "description": "Science Fiction movies exploring future technology and space"
}
```

**Errors:**
- `404 Not Found`: Kategoriya topilmadi

---

## Movies Endpoints

### 8. List Movies

**GET** `/api/movies/`

Filmlar ro'yxatini olish (paginatsiya bilan).

**Headers:**
```
Authorization: Bearer <access_token>
```

**Query Parameters:**
- `page` - Sahifa raqami (default: 1)
- `category` - Kategoriya slug bo'yicha filterlash (masalan: `sci-fi`)
- `search` - Film nomi, tavsif yoki rejissyor bo'yicha qidirish
- `ordering` - Tartibga solish (`title`, `year`, `rating`, `-rating`, etc.)

**Examples:**
- `/api/movies/` - Barcha filmlar
- `/api/movies/?page=2` - 2-sahifa
- `/api/movies/?category=sci-fi` - Faqat Sci-Fi filmlar
- `/api/movies/?search=interstellar` - "interstellar" bo'yicha qidirish
- `/api/movies/?ordering=-rating` - Reytingi bo'yicha kamayish tartibida
- `/api/movies/?category=action&ordering=year` - Action filmlar yil bo'yicha

**Response (200 OK):**
```json
{
  "count": 50,
  "next": "http://api.example.com/api/movies/?page=2",
  "previous": null,
  "results": [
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
      "poster_url": "https://example.com/posters/interstellar.jpg",
      "description": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
      "highlight": "Mind-bending sci-fi masterpiece about love and time"
    }
  ]
}
```

---

### 9. Get Movie Detail

**GET** `/api/movies/{id}/`

Bitta film haqida to'liq ma'lumot.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200 OK):**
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
  "poster_url": "https://example.com/posters/interstellar.jpg",
  "description": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.",
  "highlight": "Mind-bending sci-fi masterpiece about love and time",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

**Errors:**
- `404 Not Found`: Film topilmadi

---

### 10. Create Movie (Admin only)

**POST** `/api/movies/`

Yangi film qo'shish (faqat admin foydalanuvchilar).

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "category": 1,
  "title": "The Matrix",
  "year": 1999,
  "director": "The Wachowskis",
  "rating": "8.7",
  "duration": 136,
  "country": "USA",
  "poster_url": "https://example.com/posters/matrix.jpg",
  "description": "A computer hacker learns about the true nature of reality.",
  "highlight": "Revolutionary visual effects and philosophical depth"
}
```

**Response (201 Created):**
```json
{
  "id": 2,
  "category": {
    "id": 1,
    "name": "Sci-Fi",
    "slug": "sci-fi",
    "description": "Science Fiction movies"
  },
  "title": "The Matrix",
  "year": 1999,
  "director": "The Wachowskis",
  "rating": "8.7",
  "duration": 136,
  "country": "USA",
  "poster_url": "https://example.com/posters/matrix.jpg",
  "description": "A computer hacker learns about the true nature of reality.",
  "highlight": "Revolutionary visual effects and philosophical depth"
}
```

**Errors:**
- `400 Bad Request`: Noto'g'ri ma'lumotlar
- `401 Unauthorized`: Token yo'q yoki noto'g'ri
- `403 Forbidden`: Admin huquqlari yo'q

---

### 11. Update Movie (Admin only)

**PUT** `/api/movies/{id}/`

Filmni to'liq yangilash.

**PATCH** `/api/movies/{id}/`

Filmni qisman yangilash.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body (PUT - barcha maydonlar kerak):**
```json
{
  "category": 1,
  "title": "The Matrix Reloaded",
  "year": 2003,
  "director": "The Wachowskis",
  "rating": "7.2",
  "duration": 138,
  "country": "USA",
  "poster_url": "https://example.com/posters/matrix2.jpg",
  "description": "Neo and his allies race against time...",
  "highlight": "Spectacular action sequences"
}
```

**Request Body (PATCH - faqat kerakli maydonlar):**
```json
{
  "rating": "7.5",
  "description": "Updated description..."
}
```

**Response (200 OK):** Yangilangan film obyekti

**Errors:**
- `400 Bad Request`: Noto'g'ri ma'lumotlar
- `404 Not Found`: Film topilmadi
- `403 Forbidden`: Admin huquqlari yo'q

---

### 12. Delete Movie (Admin only)

**DELETE** `/api/movies/{id}/`

Filmni o'chirish.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (204 No Content):** Bo'sh javob

**Errors:**
- `404 Not Found`: Film topilmadi
- `403 Forbidden`: Admin huquqlari yo'q

---

## Error Responses

API xatolari umumiy formatda qaytariladi:

**400 Bad Request:**
```json
{
  "field_name": [
    "Error message for this field"
  ]
}
```

**401 Unauthorized:**
```json
{
  "detail": "Authentication credentials were not provided."
}
```

**403 Forbidden:**
```json
{
  "detail": "You do not have permission to perform this action."
}
```

**404 Not Found:**
```json
{
  "detail": "Not found."
}
```

**500 Internal Server Error:**
```json
{
  "detail": "Internal server error"
}
```

---

## Rate Limiting

Hozircha rate limiting yo'q. Kerakli bo'lsa qo'shiladi.

---

## Pagination

Barcha list endpointlarda PageNumberPagination ishlatiladi:
- Default: 10 ta natija sahifada
- `count`: Jami natijalar soni
- `next`: Keyingi sahifa URL
- `previous`: Oldingi sahifa URL
- `results`: Natijalar ro'yxati

---

## Testing with cURL

### 1. Register and Login
```bash
# Register
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@test.com","password":"pass12345","password2":"pass12345"}'

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"pass12345"}'
```

### 2. Use Token
```bash
# Get movies
curl -X GET http://localhost:8000/api/movies/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"

# Get categories
curl -X GET http://localhost:8000/api/categories/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

---

## Frontend Integration

### Axios Example

```javascript
import axios from 'axios';

const API_URL = 'https://your-api.onrender.com/api';

// Create axios instance
const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Login
export const login = async (username, password) => {
  const response = await api.post('/auth/login/', { username, password });
  localStorage.setItem('access_token', response.data.access);
  localStorage.setItem('refresh_token', response.data.refresh);
  return response.data;
};

// Get movies
export const getMovies = async (page = 1, category = null) => {
  const params = { page };
  if (category) params.category = category;
  const response = await api.get('/movies/', { params });
  return response.data;
};

// Get movie detail
export const getMovieDetail = async (id) => {
  const response = await api.get(`/movies/${id}/`);
  return response.data;
};
```
