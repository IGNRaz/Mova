# 🚀 Mova API - Quick Start Guide

Get up and running with the Mova Movie API in 5 minutes!

## 📋 Prerequisites

- Python 3.8+
- FastAPI server running on `http://localhost:8000`

## 🏃‍♂️ Quick Setup (3 Steps)

### Step 1: Initialize Database with Test Accounts
```bash
python init_db.py
```

This creates:
- **Admin**: `admin@mova.com` / `admin123`
- **User**: `user@mova.com` / `user123`
- **Test User**: `john@example.com` / `password123`

### Step 2: Start the Server (if not running)
```bash
python main.py
```

### Step 3: Test the API
Visit: http://localhost:8000/docs

## 🔑 Test Accounts

| Role | Email | Password | Permissions |
|------|-------|----------|-------------|
| Admin | `admin@mova.com` | `admin123` | Full access |
| User | `user@mova.com` | `user123` | Standard access |
| User | `john@example.com` | `password123` | Standard access |

## 🧪 Quick API Tests

### 1. Health Check
```bash
curl http://localhost:8000/health
```

### 2. Login (Get Token)
```bash
curl -X POST "http://localhost:8000/api/v1/auth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin@mova.com&password=admin123"
```

### 3. Get Current User
```bash
curl -X GET "http://localhost:8000/api/v1/auth/me" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### 4. Create a Movie (Admin Only)
```bash
curl -X POST "http://localhost:8000/api/v1/movies" \
  -H "Authorization: Bearer YOUR_ADMIN_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "The Matrix",
    "description": "A computer hacker learns about reality",
    "release_date": "1999-03-31",
    "duration": 136,
    "rating": 8.7,
    "poster_url": "https://example.com/poster.jpg"
  }'
```

### 5. Add Movie to Favorites
```bash
curl -X POST "http://localhost:8000/api/v1/favorites/1" \
  -H "Authorization: Bearer YOUR_USER_TOKEN"
```

## 📱 Interactive Testing

**Best Option**: Use the interactive API documentation at:
👉 **http://localhost:8000/docs**

1. Click "Authorize" button
2. Login with test credentials
3. Try any endpoint with the "Try it out" button

## 🔧 Common Commands

### Create a New User
```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "newuser",
    "email": "new@example.com",
    "full_name": "New User",
    "password": "password123"
  }'
```

### Get All Movies
```bash
curl -X GET "http://localhost:8000/api/v1/movies" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Admin: Get System Stats
```bash
curl -X GET "http://localhost:8000/api/v1/admin/stats" \
  -H "Authorization: Bearer YOUR_ADMIN_TOKEN"
```

## 🎯 Key Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/health` | Health check | No |
| POST | `/api/v1/auth/register` | Register user | No |
| POST | `/api/v1/auth/token` | Login | No |
| GET | `/api/v1/auth/me` | Current user | Yes |
| GET | `/api/v1/movies` | List movies | Yes |
| POST | `/api/v1/movies` | Create movie | Admin |
| POST | `/api/v1/favorites/{id}` | Add to favorites | Yes |
| GET | `/api/v1/favorites` | Get favorites | Yes |
| GET | `/api/v1/admin/users` | List all users | Admin |
| GET | `/api/v1/admin/stats` | System stats | Admin |

## 🚨 Troubleshooting

### Server won't start?
```bash
pip install -r requirements.txt
python main.py
```

### Database errors?
```bash
python init_db.py
```

### Token expired?
Login again to get a new token.

### Permission denied?
Make sure you're using the correct token for your user role.

## 📚 More Resources

- **Full Postman Guide**: `POSTMAN_GUIDE.md`
- **Complete Documentation**: `README.md`
- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

---

🎉 **You're ready to go!** Start with the interactive docs at http://localhost:8000/docs