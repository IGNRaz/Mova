# 📮 Mova API - Postman Testing Guide

This guide provides step-by-step instructions for testing the Mova Movie API using Postman.

## 🚀 Quick Setup

### Prerequisites
- **MariaDB/MySQL Server**: Ensure your MariaDB/MySQL server is running on `127.0.0.1:3306`
- **Database Credentials**: User: `root`, Password: `123`

### Setup Steps
1. **Create Database**: Run `python create_database.py` to create the `mova_db` database
2. **Initialize Database**: Run `python init_db.py` to create tables and test accounts
3. **Start the Server**: Run `python main.py` to start FastAPI server on `http://localhost:8000`
4. **Import Collection**: Use the examples below to create your Postman collection

### Database Configuration
- **Database Type**: MariaDB/MySQL
- **Host**: 127.0.0.1
- **Port**: 3306
- **Database**: mova_db
- **Connection**: mysql+pymysql://root:123@127.0.0.1:3306/mova_db

## 🔐 Authentication Setup

### Step 1: Create Environment Variables in Postman

Create a new environment in Postman with these variables:
- `base_url`: `http://localhost:8000`
- `admin_token`: (will be set automatically)
- `user_token`: (will be set automatically)

## 📋 API Endpoints Collection

### 1. 🏥 Health Check

**GET** `{{base_url}}/health`

**Headers**: None required

**Expected Response**:
```json
{
    "status": "healthy",
    "message": "Mova API is running"
}
```

---

### 2. 👤 User Registration

**POST** `{{base_url}}/api/v1/auth/register`

**Headers**:
```
Content-Type: application/json
```

**Body** (raw JSON):
```json
{
    "username": "newuser",
    "email": "newuser@example.com",
    "full_name": "New User",
    "password": "newpassword123"
}
```

**Expected Response**:
```json
{
    "id": 4,
    "username": "newuser",
    "email": "newuser@example.com",
    "full_name": "New User",
    "is_active": true,
    "is_admin": false
}
```

---

### 3. 🔑 Admin Login

**POST** `{{base_url}}/api/v1/auth/token`

**Headers**:
```
Content-Type: application/x-www-form-urlencoded
```

**Body** (x-www-form-urlencoded):
```
username: admin
password: admin123
```

**Expected Response**:
```json
{
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer"
}
```

**Post-response Script** (to save token):
```javascript
if (pm.response.code === 200) {
    const response = pm.response.json();
    pm.environment.set("admin_token", response.access_token);
}
```

---

### 4. 🔑 User Login

**POST** `{{base_url}}/api/v1/auth/token`

**Headers**:
```
Content-Type: application/x-www-form-urlencoded
```

**Body** (x-www-form-urlencoded):
```
username: testuser
password: user123
```

**Post-response Script**:
```javascript
if (pm.response.code === 200) {
    const response = pm.response.json();
    pm.environment.set("user_token", response.access_token);
}
```

---

### 5. 🚪 Logout

**POST** `{{base_url}}/api/v1/auth/logout`

**Headers**:
```
Authorization: Bearer {{user_token}}
```

**Expected Response**:
```json
{
    "message": "User testuser logged out successfully"
}
```

**Post-response Script** (to clear token):
```javascript
if (pm.response.code === 200) {
    pm.environment.unset("user_token");
    // Or pm.environment.unset("admin_token"); for admin logout
}
```

---

### 6. 👤 Get Current User

**GET** `{{base_url}}/api/v1/auth/me`

**Headers**:
```
Authorization: Bearer {{user_token}}
```

**Expected Response**:
```json
{
    "id": 2,
    "username": "testuser",
    "email": "user@mova.com",
    "full_name": "Test User",
    "profile_picture_url": null,
    "bio": null,
    "favorite_genres": null,
    "date_of_birth": null,
    "country": null,
    "phone_number": null,
    "is_active": true,
    "is_admin": false,
    "is_banned": false,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
}
```

---

### 7. ✏️ Update User Profile

**PUT** `{{base_url}}/api/v1/auth/me`

**Headers**:
```
Authorization: Bearer {{user_token}}
Content-Type: application/json
```

**Body** (raw JSON):
```json
{
    "full_name": "Updated Test User",
    "bio": "I love watching movies!",
    "country": "USA",
    "phone_number": "+1234567890",
    "favorite_genres": "Action,Comedy,Drama"
}
```

**Expected Response**:
```json
{
    "id": 2,
    "username": "testuser",
    "email": "user@mova.com",
    "full_name": "Updated Test User",
    "profile_picture_url": null,
    "bio": "I love watching movies!",
    "favorite_genres": "Action,Comedy,Drama",
    "date_of_birth": null,
    "country": "USA",
    "phone_number": "+1234567890",
    "is_active": true,
    "is_admin": false,
    "is_banned": false,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T12:00:00"
}
```

---

### 8. 📷 Upload Profile Picture

**POST** `{{base_url}}/api/v1/upload/profile-picture`

**Headers**:
```
Authorization: Bearer {{user_token}}
```

**Body** (form-data):
- Key: `file`
- Type: File
- Value: Select an image file (JPG, PNG, GIF, WebP - max 5MB)

**Expected Response**:
```json
{
    "message": "Profile picture uploaded successfully",
    "profile_picture_url": "/uploads/profile_pictures/uuid-filename.jpg",
    "user": {
        "id": 2,
        "username": "testuser",
        "email": "user@mova.com",
        "full_name": "Updated Test User",
        "profile_picture_url": "/uploads/profile_pictures/uuid-filename.jpg",
        "bio": "I love watching movies!",
        "favorite_genres": "Action,Comedy,Drama",
        "date_of_birth": null,
        "country": "USA",
        "phone_number": "+1234567890",
        "is_active": true,
        "is_admin": false,
        "is_banned": false,
        "created_at": "2024-01-01T00:00:00",
        "updated_at": "2024-01-01T12:30:00"
    }
}
```

---

### 9. 🗑️ Delete Profile Picture

**DELETE** `{{base_url}}/api/v1/upload/profile-picture`

**Headers**:
```
Authorization: Bearer {{user_token}}
```

**Expected Response**:
```json
{
    "message": "Profile picture deleted successfully",
    "user": {
        "id": 2,
        "username": "testuser",
        "email": "user@mova.com",
        "full_name": "Updated Test User",
        "profile_picture_url": null,
        "bio": "I love watching movies!",
        "favorite_genres": "Action,Comedy,Drama",
        "date_of_birth": null,
        "country": "USA",
        "phone_number": "+1234567890",
        "is_active": true,
        "is_admin": false,
        "is_banned": false,
        "created_at": "2024-01-01T00:00:00",
        "updated_at": "2024-01-01T12:45:00"
    }
}
```

---

### 6. 🎬 Get All Movies

**GET** `{{base_url}}/api/v1/movies`

**Headers**:
```
Authorization: Bearer {{user_token}}
```

**Query Parameters** (optional):
- `skip`: 0
- `limit`: 10
- `search`: (movie title to search)

---

### 7. 🎬 Create Movie (Admin Only)

**POST** `{{base_url}}/api/v1/movies`

**Headers**:
```
Authorization: Bearer {{admin_token}}
Content-Type: application/json
```

**Body** (raw JSON):
```json
{
    "title": "The Matrix",
    "description": "A computer hacker learns from mysterious rebels about the true nature of his reality.",
    "release_date": "1999-03-31",
    "duration": 136,
    "rating": 8.7,
    "poster_url": "https://example.com/matrix-poster.jpg",
    "trailer_url": "https://example.com/matrix-trailer.mp4",
    "genre_ids": [1, 2],
    "actor_ids": [1, 2],
    "studio_id": 1
}
```

---

### 8. ⭐ Add Movie to Favorites

**POST** `{{base_url}}/api/v1/favorites/1`

**Headers**:
```
Authorization: Bearer {{user_token}}
```

**Expected Response**:
```json
{
    "message": "Movie added to favorites"
}
```

---

### 9. ⭐ Get User Favorites

**GET** `{{base_url}}/api/v1/favorites`

**Headers**:
```
Authorization: Bearer {{user_token}}
```

---

### 10. ⭐ Remove from Favorites

**DELETE** `{{base_url}}/api/v1/favorites/1`

**Headers**:
```
Authorization: Bearer {{user_token}}
```

---

### 11. 🎭 Create Genre (Admin Only)

**POST** `{{base_url}}/api/v1/genres`

**Headers**:
```
Authorization: Bearer {{admin_token}}
Content-Type: application/json
```

**Body** (raw JSON):
```json
{
    "name": "Action",
    "description": "High-energy movies with exciting sequences"
}
```

---

### 12. 🎭 Get All Genres

**GET** `{{base_url}}/api/v1/genres`

**Headers**:
```
Authorization: Bearer {{user_token}}
```

---

### 13. 👨‍💼 Admin - Get All Users

**GET** `{{base_url}}/api/v1/admin/users`

**Headers**:
```
Authorization: Bearer {{admin_token}}
```

---

### 14. 👨‍💼 Admin - Get System Stats

**GET** `{{base_url}}/api/v1/admin/stats`

**Headers**:
```
Authorization: Bearer {{admin_token}}
```

**Expected Response**:
```json
{
    "users": {
        "total": 3,
        "active": 3,
        "admins": 1,
        "inactive": 0
    },
    "movies": {
        "total": 0
    },
    "favorites": {
        "total": 0
    }
}
```

---

### 15. 👨‍💼 Admin - Toggle User Admin Status

**POST** `{{base_url}}/api/v1/admin/users/2/toggle-admin`

**Headers**:
```
Authorization: Bearer {{admin_token}}
```

---

## 🔄 Testing Workflow

### For Regular Users:
1. Register a new user OR use existing: `testuser` / `user123`
2. Login to get access token
3. Test movie browsing, favorites, and user profile endpoints

### For Admins:
1. Login with admin credentials: `admin` / `admin123`
2. Test all user endpoints plus admin-only features
3. Create movies, genres, actors, studios
4. Manage users and view system statistics

## 🚨 Common Error Responses

### 401 Unauthorized
```json
{
    "detail": "Not authenticated"
}
```

### 403 Forbidden
```json
{
    "detail": "Not enough permissions"
}
```

### 404 Not Found
```json
{
    "detail": "Movie not found"
}
```

### 422 Validation Error
```json
{
    "detail": [
        {
            "loc": ["body", "email"],
            "msg": "field required",
            "type": "value_error.missing"
        }
    ]
}
```

## 💡 Tips for Testing

1. **Database Setup**: Ensure MariaDB/MySQL is running before starting the API
2. **Always login first** to get your access token
3. **Use environment variables** for tokens to avoid copying/pasting
4. **Test error cases** by providing invalid data
5. **Check response status codes** to ensure proper behavior
6. **Use the interactive docs** at `http://localhost:8000/docs` for quick testing
7. **Database Connection**: The API now uses MariaDB/MySQL instead of SQLite for better performance

## 🗄️ Database Information

- **Database Engine**: MariaDB/MySQL
- **Connection Pool**: Configured with pre-ping and connection recycling
- **Character Set**: UTF8MB4 for full Unicode support
- **Test Accounts**: Created automatically during initialization

### Available Test Accounts
- **Admin**: admin / admin123 (Full access)
- **User 1**: testuser / user123 (Standard access)
- **User 2**: johndoe / password123 (Standard access)

## 🔗 Quick Links

- **API Documentation**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

---

Happy Testing! 🎉