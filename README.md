# Mova - Complete Movie Application

A full-stack movie application consisting of a **Flutter mobile app** and a **FastAPI backend** with comprehensive movie management, user authentication, and favorites system.

## 🏗️ Project Structure

```
Cinema/
├── Mova-main/          # Flutter Mobile Application
│   ├── lib/
│   │   ├── core/       # Core utilities and constants
│   │   ├── data/       # Data layer (repositories, models)
│   │   ├── domain/     # Domain layer (entities, use cases)
│   │   ├── presentation/ # UI layer (pages, widgets, blocs)
│   │   └── main.dart   # App entry point
│   ├── assets/         # App assets (icons, images)
│   └── pubspec.yaml    # Flutter dependencies
├── Mova_/              # FastAPI Backend Server
│   ├── app/            # Backend application code
│   ├── uploads/        # File uploads (posters, trailers, profiles)
│   ├── main.py         # FastAPI server entry point
│   └── requirements.txt # Python dependencies
└── README.md           # This file
```

## 📱 Flutter Mobile App (Mova-main/)

### Features
- 🎬 **Movie Browsing**: Browse and search movies with beautiful UI
- 👤 **User Authentication**: Login and registration system
- ❤️ **Favorites**: Save and manage favorite movies
- 🔍 **Search**: Advanced movie search functionality
- 📱 **Responsive Design**: Optimized for mobile devices
- 🎨 **Modern UI**: Material Design with custom animations

### Key Dependencies
- `flutter_bloc` - State management
- `http` - API communication
- `cached_network_image` - Image caching
- `google_fonts` - Custom typography
- `animate_do` - Smooth animations
- `carousel_slider` - Movie carousels
- `shared_preferences` - Local storage
- `flutter_secure_storage` - Secure token storage

### Getting Started (Flutter App)

1. **Prerequisites**
   - Flutter SDK (>=2.19.4)
   - Dart SDK
   - Android Studio / VS Code
   - Android/iOS device or emulator

2. **Installation**
   ```bash
   cd Mova-main
   flutter pub get
   flutter run
   ```

3. **Build for Release**
   ```bash
   flutter build apk --release  # Android
   flutter build ios --release  # iOS
   ```

## 🚀 FastAPI Backend (Mova_/)

### Features
- 🔐 **JWT Authentication**: Secure user authentication
- 🎬 **Movie Management**: Complete CRUD operations
- 👥 **User Management**: User profiles and preferences
- ❤️ **Favorites System**: Personal movie collections
- 🎭 **Rich Relationships**: Movies, genres, actors, studios
- 📊 **Review System**: User ratings and reviews
- 🔍 **Search API**: Advanced movie search
- 📁 **File Upload**: Movie posters, trailers, profile pictures

### Getting Started (Backend)

1. **Prerequisites**
   - Python 3.8+
   - PostgreSQL (optional, uses SQLite by default)

2. **Installation**
   ```bash
   cd Mova_
   pip install -r requirements.txt
   ```

3. **Environment Setup**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Run the Server**
   ```bash
   python main.py
   # Or using uvicorn
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

5. **Access API Documentation**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## 📡 API Endpoints & Postman Collection

### Authentication Endpoints
```
POST /api/v1/auth/register     # Register new user
POST /api/v1/auth/token        # Login and get JWT token
GET  /api/v1/auth/me           # Get current user info
```

### Movie Management
```
GET    /api/v1/movies/              # Get all movies (with search)
GET    /api/v1/movies/{movie_id}    # Get specific movie
POST   /api/v1/movies/              # Create movie (admin only)
PUT    /api/v1/movies/{movie_id}    # Update movie (admin only)
DELETE /api/v1/movies/{movie_id}    # Delete movie (admin only)
```

### Favorites System
```
GET    /api/v1/favorites/                    # Get user's favorites
POST   /api/v1/favorites/{movie_id}         # Add to favorites
DELETE /api/v1/favorites/{movie_id}         # Remove from favorites
GET    /api/v1/favorites/{movie_id}/check   # Check if favorited
```

### Content Management
```
# Genres
GET  /api/v1/genres/              # Get all genres
GET  /api/v1/genres/{genre_id}    # Get specific genre
POST /api/v1/genres/              # Create genre (admin)

# Actors
GET  /api/v1/actors/              # Get all actors
GET  /api/v1/actors/{actor_id}    # Get specific actor
POST /api/v1/actors/              # Create actor (admin)

# Studios
GET  /api/v1/studios/             # Get all studios
GET  /api/v1/studios/{studio_id}  # Get specific studio
POST /api/v1/studios/             # Create studio (admin)
```

### 📮 Postman Collections

The project includes several Postman collections for API testing:

1. **`Mova_API_Postman_Collection.json`** - Complete API collection
2. **`Mova_API_Updated_Collection.json`** - Updated endpoints
3. **`Mova_User_Collection.json`** - User-specific endpoints
4. **`Mova_Admin_Collection.json`** - Admin-only endpoints
5. **`Mova_API_Environment.json`** - Environment variables

#### Import to Postman:
1. Open Postman
2. Click "Import" button
3. Select the JSON files from `Mova_/` directory
4. Import the environment file for variables

#### Example API Calls:

**Register User:**
```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
     -H "Content-Type: application/json" \
     -d '{
       "username": "johndoe",
       "email": "john@example.com", 
       "password": "secretpassword",
       "full_name": "John Doe"
     }'
```

**Get Movies:**
```bash
curl -X GET "http://localhost:8000/api/v1/movies/" \
     -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

**Add to Favorites:**
```bash
curl -X POST "http://localhost:8000/api/v1/favorites/1" \
     -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

## 🔧 Development Setup

### Full Stack Development

1. **Start Backend Server**
   ```bash
   cd Mova_
   python main.py
   ```

2. **Start Flutter App** (in new terminal)
   ```bash
   cd Mova-main
   flutter run
   ```

3. **Configure API Base URL**
   - Update the API base URL in Flutter app to point to your backend
   - Default: `http://localhost:8000` or `http://10.0.2.2:8000` for Android emulator

### Database Schema

The backend uses the following main entities:
- **Users**: Authentication and profiles
- **Movies**: Movie information with metadata
- **Genres**: Movie categories
- **Actors**: Cast information
- **Studios**: Production companies
- **Favorites**: User's favorite movies
- **Reviews**: User ratings and comments

## 🛠️ Technologies Used

### Frontend (Flutter)
- **Flutter**: Cross-platform mobile framework
- **Dart**: Programming language
- **BLoC**: State management pattern
- **HTTP**: API communication
- **Material Design**: UI components

### Backend (FastAPI)
- **FastAPI**: Modern Python web framework
- **SQLAlchemy**: ORM for database operations
- **JWT**: Authentication tokens
- **Pydantic**: Data validation
- **SQLite/PostgreSQL**: Database options

## 📝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Support

For support and questions:
- Create an issue in the GitHub repository
- Check the API documentation at `/docs` endpoint
- Review the Postman collections for API examples

---

**Happy Coding! 🎬📱**
