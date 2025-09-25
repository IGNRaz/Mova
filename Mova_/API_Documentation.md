# Mova API Documentation

## Overview
The Mova API is a RESTful API for managing movies, actors, studios, and genres. This API supports file uploads for movie posters, trailers, and full video files.

## Base URL
```
http://localhost:8000
```

## Authentication
All endpoints (except health check) require Bearer token authentication.

### Login
```http
POST /api/v1/auth/token
Content-Type: application/x-www-form-urlencoded

username=admin&password=admin123
```

**Response:**
```json
{
  "access_token": "your_jwt_token_here",
  "token_type": "bearer"
}
```

## Movies Endpoints

### Create Movie with File Uploads
```http
POST /api/v1/movies/
Authorization: Bearer {token}
Content-Type: multipart/form-data
```

**Form Data Parameters:**
- `title` (string, required): Movie title
- `description` (string, required): Movie description
- `duration` (integer, required): Duration in minutes
- `release_date` (string, required): Release date in YYYY-MM-DD format
- `rating` (float, optional): Movie rating (0.0-10.0)
- `genre_ids` (string, required): JSON array of genre IDs, e.g., "[1,2,3]"
- `actor_ids` (string, required): JSON array of actor IDs, e.g., "[1,2]"
- `studio_ids` (string, required): JSON array of studio IDs, e.g., "[1]"
- `poster` (file, optional): Movie poster image (JPG/PNG)
- `trailer` (file, optional): Movie trailer video (MP4/AVI/MOV)
- `video` (file, optional): Full movie video file (MP4/AVI/MOV)

**File Upload Structure:**
- **Poster files** are saved to: `uploads/movie_posters/`
- **Trailer files** are saved to: `uploads/movie_trailers/`
- **Video files** are saved to: `uploads/movie_videos/`

Each file is given a unique filename using UUID to prevent conflicts.

**Example Request:**
```bash
curl -X POST "http://localhost:8000/api/v1/movies/" \
  -H "Authorization: Bearer your_token_here" \
  -F "title=Inception" \
  -F "description=A mind-bending thriller about dreams within dreams" \
  -F "duration=148" \
  -F "release_date=2010-07-16" \
  -F "rating=8.8" \
  -F "genre_ids=[2,4]" \
  -F "actor_ids=[6]" \
  -F "studio_ids=[8]" \
  -F "poster=@/path/to/inception_poster.jpg" \
  -F "trailer=@/path/to/inception_trailer.mp4" \
  -F "video=@/path/to/inception_full_movie.mp4"
```

**Response:**
```json
{
  "id": 1,
  "title": "Inception",
  "description": "A mind-bending thriller about dreams within dreams",
  "duration": 148,
  "release_date": "2010-07-16",
  "rating": 8.8,
  "poster_url": "http://localhost:8000/uploads/movie_posters/uuid_inception_poster.jpg",
  "trailer_url": "http://localhost:8000/uploads/movie_trailers/uuid_inception_trailer.mp4",
  "video_file_path": "http://localhost:8000/uploads/movie_videos/uuid_inception_full_movie.mp4",
  "genres": [...],
  "actors": [...],
  "studios": [...]
}
```

### Get All Movies
```http
GET /api/v1/movies/
Authorization: Bearer {token}
```

### Get Movie by ID
```http
GET /api/v1/movies/{movie_id}
Authorization: Bearer {token}
```

## Actors Endpoints

### Get All Actors
```http
GET /api/v1/actors/
Authorization: Bearer {token}
```

### Create Actor
```http
POST /api/v1/actors/
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Actor Name",
  "image_url": "https://example.com/actor.jpg"
}
```

## Studios Endpoints

### Get All Studios
```http
GET /api/v1/studios/
Authorization: Bearer {token}
```

### Create Studio
```http
POST /api/v1/studios/
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Studio Name"
}
```

## Genres Endpoints

### Get All Genres
```http
GET /api/v1/genres/
Authorization: Bearer {token}
```

### Create Genre
```http
POST /api/v1/genres/
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Genre Name",
  "description": "Genre description"
}
```

## File Upload Guidelines

### Supported File Types
- **Images (Posters)**: JPG, JPEG, PNG
- **Videos (Trailers & Movies)**: MP4, AVI, MOV

### File Size Limits
- **Poster images**: Up to 10MB
- **Trailer videos**: Up to 100MB
- **Full movie videos**: Up to 2GB

### File Storage Structure
```
uploads/
├── movie_posters/
│   ├── uuid_movie1_poster.jpg
│   └── uuid_movie2_poster.png
├── movie_trailers/
│   ├── uuid_movie1_trailer.mp4
│   └── uuid_movie2_trailer.mov
└── movie_videos/
    ├── uuid_movie1_video.mp4
    └── uuid_movie2_video.avi
```

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid file format. Supported formats: jpg, jpeg, png"
}
```

### 401 Unauthorized
```json
{
  "detail": "Not authenticated"
}
```

### 422 Validation Error
```json
{
  "detail": [
    {
      "loc": ["body", "title"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

## Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy"
}
```

## Notes
- All file uploads are optional, but at least one of poster, trailer, or video should be provided for a complete movie entry
- Files are automatically renamed with UUIDs to prevent naming conflicts
- The API returns full URLs for uploaded files that can be used directly in client applications
- Authentication tokens expire after a certain period and need to be refreshed