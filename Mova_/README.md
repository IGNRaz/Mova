# Mova - Movie Application API

A comprehensive FastAPI-based movie application with user authentication, favorites management, and complete movie database functionality.

## Features

- 🎬 **Movie Management**: Complete CRUD operations for movies, genres, actors, and studios
- 👤 **User Authentication**: JWT-based authentication with registration and login
- ❤️ **Favorites System**: Save and manage favorite movies for users
- 🔍 **Search Functionality**: Search movies by title
- 🔐 **Role-based Access**: Admin and user roles with appropriate permissions
- 📊 **Review System**: Users can rate and review movies
- 🎭 **Rich Relationships**: Many-to-many relationships between movies, genres, actors, and studios

## Database Schema

The application uses the following main entities:
- **Users**: User accounts with profiles and preferences
- **Movies**: Movie information with metadata
- **Genres**: Movie categories
- **Actors**: Movie cast information
- **Studios**: Production companies
- **Favorites**: User's favorite movies
- **Reviews**: User ratings and comments

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Mova_
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` file with your database credentials and JWT secret:
   ```
   DATABASE_URL=postgresql://username:password@localhost/mova_db
   SECRET_KEY=your-secret-key-here
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

4. **Set up the database**
   - Create a PostgreSQL database named `mova_db`
   - The application will automatically create tables on startup

5. **Run the application**
   ```bash
   python main.py
   ```
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

## API Documentation

Once the application is running, you can access:
- **Interactive API docs**: http://localhost:8000/docs
- **ReDoc documentation**: http://localhost:8000/redoc

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/token` - Login and get access token
- `GET /api/v1/auth/me` - Get current user information

### Movies
- `GET /api/v1/movies/` - Get all movies (with optional search)
- `GET /api/v1/movies/{movie_id}` - Get specific movie
- `POST /api/v1/movies/` - Create movie (admin only)
- `PUT /api/v1/movies/{movie_id}` - Update movie (admin only)
- `DELETE /api/v1/movies/{movie_id}` - Delete movie (admin only)

### Favorites
- `GET /api/v1/favorites/` - Get user's favorite movies
- `POST /api/v1/favorites/{movie_id}` - Add movie to favorites
- `DELETE /api/v1/favorites/{movie_id}` - Remove movie from favorites
- `GET /api/v1/favorites/{movie_id}/check` - Check if movie is favorited

### Genres
- `GET /api/v1/genres/` - Get all genres
- `GET /api/v1/genres/{genre_id}` - Get specific genre
- `POST /api/v1/genres/` - Create genre (admin only)

### Actors
- `GET /api/v1/actors/` - Get all actors
- `GET /api/v1/actors/{actor_id}` - Get specific actor
- `POST /api/v1/actors/` - Create actor (admin only)

### Studios
- `GET /api/v1/studios/` - Get all studios
- `GET /api/v1/studios/{studio_id}` - Get specific studio
- `POST /api/v1/studios/` - Create studio (admin only)

## Usage Examples

### Register a new user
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

### Login and get token
```bash
curl -X POST "http://localhost:8000/api/v1/auth/token" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=johndoe&password=secretpassword"
```

### Add movie to favorites
```bash
curl -X POST "http://localhost:8000/api/v1/favorites/1" \
     -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Search movies
```bash
curl "http://localhost:8000/api/v1/movies/?search=avengers"
```

## Project Structure

```
Mova_/
├── app/
│   ├── __init__.py
│   ├── models.py          # SQLAlchemy database models
│   ├── schemas.py         # Pydantic schemas
│   ├── database.py        # Database configuration
│   ├── auth.py           # Authentication utilities
│   ├── crud.py           # Database operations
│   └── routers/          # API route handlers
│       ├── __init__.py
│       ├── auth.py
│       ├── movies.py
│       ├── favorites.py
│       ├── genres.py
│       ├── actors.py
│       └── studios.py
├── main.py               # FastAPI application
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variables template
└── README.md           # This file
```

## Development

### Adding New Features
1. Update database models in `app/models.py`
2. Create corresponding Pydantic schemas in `app/schemas.py`
3. Add CRUD operations in `app/crud.py`
4. Create API routes in appropriate router files
5. Include the router in `main.py`

### Database Migrations
For production use, consider using Alembic for database migrations:
```bash
alembic init alembic
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.