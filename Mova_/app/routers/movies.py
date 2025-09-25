from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile, File, Form
from sqlalchemy.orm import Session
import uuid
import os
from pathlib import Path

from app import crud, schemas, models
from app.database import get_db
from app.auth import get_current_active_user, get_current_admin_user

router = APIRouter(prefix="/movies", tags=["movies"])


@router.get("/", response_model=List[schemas.Movie])
def read_movies(
    skip: int = 0,
    limit: int = 100,
    search: str = Query(None, description="Search movies by title"),
    db: Session = Depends(get_db)
):
    """Get all movies with optional search."""
    if search:
        movies = crud.search_movies(db, query=search, skip=skip, limit=limit)
    else:
        movies = crud.get_movies(db, skip=skip, limit=limit)
    return movies


@router.get("/{movie_id}", response_model=schemas.Movie)
def read_movie(movie_id: int, db: Session = Depends(get_db)):
    """Get a specific movie by ID."""
    db_movie = crud.get_movie(db, movie_id=movie_id)
    if db_movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return db_movie


@router.post("/", response_model=schemas.Movie)
async def create_movie(
    title: str = Form(...),
    description: str = Form(None),
    release_date: str = Form(None),
    duration: int = Form(None),
    rating: float = Form(0.0),
    genre_ids: str = Form(None),  # JSON string of list
    actor_ids: str = Form(None),  # JSON string of list
    studio_ids: str = Form(None),  # JSON string of list
    poster: UploadFile = File(None),
    trailer: UploadFile = File(None),
    video: UploadFile = File(None),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin_user)
):
    """Create a new movie with optional poster and trailer upload (admin only)."""
    import json
    from datetime import datetime
    
    # Handle poster upload if provided
    poster_url = None
    if poster:
        # Validate file type
        allowed_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}
        file_extension = Path(poster.filename).suffix.lower()
        
        if file_extension not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid poster file type. Allowed types: {', '.join(allowed_extensions)}"
            )
        
        # Create uploads directory if it doesn't exist
        upload_dir = Path("uploads/movie_posters")
        upload_dir.mkdir(parents=True, exist_ok=True)
        
        # Generate unique filename
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = upload_dir / unique_filename
        
        # Save the file
        with open(file_path, "wb") as buffer:
            await poster.seek(0)  # Reset file pointer
            content = await poster.read()
            buffer.write(content)
        
        poster_url = f"/uploads/movie_posters/{unique_filename}"
    
    # Handle trailer upload if provided
    trailer_url = None
    if trailer:
        # Validate file type
        allowed_extensions = {'.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm', '.mkv'}
        file_extension = Path(trailer.filename).suffix.lower()
        
        if file_extension not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid trailer file type. Allowed types: {', '.join(allowed_extensions)}"
            )
        
        # Create uploads directory if it doesn't exist
        upload_dir = Path("uploads/movie_trailers")
        upload_dir.mkdir(parents=True, exist_ok=True)
        
        # Generate unique filename
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = upload_dir / unique_filename
        
        # Save the file
        with open(file_path, "wb") as buffer:
            await trailer.seek(0)  # Reset file pointer
            content = await trailer.read()
            buffer.write(content)
        
        trailer_url = f"/uploads/movie_trailers/{unique_filename}"
    
    # Handle video file upload if provided (separate from trailer)
    video_file_path = None
    if video:
        # Validate file type
        allowed_extensions = {'.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm', '.mkv'}
        file_extension = Path(video.filename).suffix.lower()
        
        if file_extension not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid video file type. Allowed types: {', '.join(allowed_extensions)}"
            )
        
        # Create uploads directory for full movies
        upload_dir = Path("uploads/movie_videos")
        upload_dir.mkdir(parents=True, exist_ok=True)
        
        # Generate unique filename
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = upload_dir / unique_filename
        
        # Save the file
        with open(file_path, "wb") as buffer:
            await video.seek(0)  # Reset file pointer
            content = await video.read()
            buffer.write(content)
        
        video_file_path = f"/uploads/movie_videos/{unique_filename}"
    
    # Parse JSON strings for IDs
    parsed_genre_ids = None
    parsed_actor_ids = None
    parsed_studio_ids = None
    
    if genre_ids:
        try:
            parsed_genre_ids = json.loads(genre_ids)
        except json.JSONDecodeError:
            raise HTTPException(status_code=400, detail="Invalid genre_ids format")
    
    if actor_ids:
        try:
            parsed_actor_ids = json.loads(actor_ids)
        except json.JSONDecodeError:
            raise HTTPException(status_code=400, detail="Invalid actor_ids format")
    
    if studio_ids:
        try:
            parsed_studio_ids = json.loads(studio_ids)
        except json.JSONDecodeError:
            raise HTTPException(status_code=400, detail="Invalid studio_ids format")
    
    # Parse release_date if provided
    parsed_release_date = None
    if release_date:
        try:
            parsed_release_date = datetime.fromisoformat(release_date.replace('Z', '+00:00'))
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid release_date format. Use ISO format.")
    
    # Create movie schema object
    movie_data = schemas.MovieCreate(
        title=title,
        description=description,
        release_date=parsed_release_date,
        duration=duration,
        rating=rating,
        poster_url=poster_url,
        trailer_url=trailer_url,
        video_file_path=video_file_path,
        genre_ids=parsed_genre_ids,
        actor_ids=parsed_actor_ids,
        studio_ids=parsed_studio_ids
    )
    
    return crud.create_movie(db=db, movie=movie_data)


@router.put("/{movie_id}", response_model=schemas.Movie)
def update_movie(
    movie_id: int,
    movie_update: schemas.MovieUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin_user)
):
    """Update a movie (admin only)."""
    db_movie = crud.update_movie(db, movie_id=movie_id, movie_update=movie_update)
    if db_movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return db_movie


@router.delete("/{movie_id}")
def delete_movie(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin_user)
):
    """Delete a movie (admin only)."""
    success = crud.delete_movie(db, movie_id=movie_id)
    if not success:
        raise HTTPException(status_code=404, detail="Movie not found")
    return {"message": "Movie deleted successfully"}