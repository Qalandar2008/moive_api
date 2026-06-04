# Render Serverga Deploy Qilish Bo'yicha Ko'rsatma

## 1. Render.com da Akkaunt Yaratish

1. [render.com](https://render.com) sahifasiga o'ting
2. "Get Started" tugmasini bosing
3. GitHub akkauntingiz bilan ro'yxatdan o'ting

## 2. PostgreSQL Database Yaratish

1. Render dashboard dan "New +" tugmasini bosing
2. "PostgreSQL" ni tanlang
3. Ma'lumotlarni kiriting:
   - **Name**: `movie-catalog-db`
   - **Database**: `movie_catalog`
   - **User**: `movie_catalog_user`
   - **Region**: O'zingizga yaqin regionni tanlang
   - **Plan**: Free yoki to'lov rejasi
4. "Create Database" tugmasini bosing
5. Database yaratilgandan so'ng, **Internal Database URL** ni nusxalang

## 3. Web Service Yaratish

1. Render dashboard dan "New +" tugmasini bosing
2. "Web Service" ni tanlang
3. GitHub repository'ni ulang
4. Ma'lumotlarni kiriting:
   - **Name**: `movie-catalog-api`
   - **Region**: Database bilan bir xil region
   - **Branch**: `main` yoki `master`
   - **Root Directory**: `backend`
   - **Runtime**: `Python 3`
   - **Build Command**: `./build.sh`
   - **Start Command**: `gunicorn config.wsgi:application`

## 4. Environment Variables Sozlash

Web Service sozlamalarida "Environment" bo'limiga o'ting va quyidagi o'zgaruvchilarni qo'shing:

```
SECRET_KEY=random-secret-key-generator-dan-oling
DEBUG=False
ALLOWED_HOSTS=your-app-name.onrender.com
DATABASE_URL=postgres://user:password@host:5432/dbname
CORS_ALLOWED_ORIGINS=https://your-frontend-url.com
```

**Eslatma**: 
- `SECRET_KEY` uchun [Django Secret Key Generator](https://djecrety.ir/) dan foydalanishingiz mumkin
- `DATABASE_URL` ni 2-qadamda nusxalagan Internal Database URL dan oling
- `ALLOWED_HOSTS` ga Render tomonidan berilgan URL ni kiriting (masalan: `movie-catalog-api.onrender.com`)

## 5. Build Script Huquqlarini Berish

Agar `build.sh` fayli ishlamaydigan bo'lsa, uni executable qilish kerak:

```bash
chmod +x build.sh
```

Keyin git ga commit qiling:

```bash
git add build.sh
git commit -m "Make build script executable"
git push
```

## 6. Deploy

1. "Create Web Service" tugmasini bosing
2. Render avtomatik ravishda build va deploy qiladi
3. Build logs ni kuzating:
   - Dependencies o'rnatiladi
   - Static fayllar to'planadi
   - Migrations bajariladi
4. Deploy muvaffaqiyatli bo'lganda, URL tayyor bo'ladi

## 7. Superuser Yaratish

Render Shell orqali superuser yaratish:

1. Web Service sahifasida "Shell" tugmasini bosing
2. Quyidagi buyruqni bajaring:

```bash
python manage.py createsuperuser
```

3. Username, email va parolni kiriting

## 8. Admin Panelga Kirish

Deploy bo'lgan URL ga `/admin/` qo'shing:
```
https://your-app-name.onrender.com/admin/
```

Superuser login ma'lumotlari bilan kiring va kategoriya hamda filmlar qo'shing.

## 9. API Testlash

Postman yoki cURL bilan test qiling:

### Register
```bash
curl -X POST https://your-app-name.onrender.com/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "securepass123",
    "password2": "securepass123"
  }'
```

### Login
```bash
curl -X POST https://your-app-name.onrender.com/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "securepass123"
  }'
```

### Get Movies (token bilan)
```bash
curl -X GET https://your-app-name.onrender.com/api/movies/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Muammolarni Hal Qilish

### Build Failed
- `build.sh` faylining huquqlarini tekshiring
- Logs ni diqqat bilan o'qing
- `requirements.txt` da barcha dependencies borligini tekshiring

### Database Connection Error
- `DATABASE_URL` to'g'ri kiritilganligini tekshiring
- Database va Web Service bir xil regionda ekanligini tekshiring
- Internal Database URL ishlatilganligini tekshiring (External emas)

### Static Files yuklanmayapti
- `STATIC_ROOT` to'g'ri sozlanganligini tekshiring
- `python manage.py collectstatic` bajarilganligini tekshiring
- WhiteNoise middleware to'g'ri o'rnatilganligini tekshiring

### CORS Errors
- `CORS_ALLOWED_ORIGINS` da frontend URL borligini tekshiring
- HTTPS protokoli ishlatilganligini tekshiring
- Browser console da aniq xato xabarini o'qing

## Avtomatik Deploy

Render avtomatik ravishda har bir git push da yangilanadi:

1. Kod o'zgarishlarini qiling
2. Git ga commit qiling
3. Push qiling
4. Render avtomatik rebuild qiladi

## Monitoring

Render dashboard dan:
- Logs ni ko'rish
- Metrics ni kuzatish
- Environment variables ni tahrirlash
- Manual deploy qilish
