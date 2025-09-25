from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
import os
import uuid
from pathlib import Path

from app import crud, models
from app.database import get_db
from app.auth import get_current_active_user

router = APIRouter(prefix="/upload", tags=["upload"])

# Create uploads directories if they don't exist
PROFILE_UPLOAD_DIR = Path("uploads/profile_pictures")
MOVIE_POSTER_DIR = Path("uploads/movie_posters")
MOVIE_TRAILER_DIR = Path("uploads/movie_trailers")

PROFILE_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
MOVIE_POSTER_DIR.mkdir(parents=True, exist_ok=True)
MOVIE_TRAILER_DIR.mkdir(parents=True, exist_ok=True)

# Allowed file extensions
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}
VIDEO_EXTENSIONS = {".mp4", ".avi", ".mov", ".mkv", ".webm"}
MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5MB
MAX_VIDEO_SIZE = 100 * 1024 * 1024  # 100MB


@router.post("/profile-picture")
async def upload_profile_picture(
    file: UploadFile = File(...),
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Upload a profile picture for the current user."""
    
    # Validate file extension
    file_extension = Path(file.filename).suffix.lower()
    if file_extension not in IMAGE_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type not allowed. Allowed types: {', '.join(IMAGE_EXTENSIONS)}"
        )
    
    # Validate file size
    file_content = await file.read()
    if len(file_content) > MAX_IMAGE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File too large. Maximum size: {MAX_IMAGE_SIZE // (1024*1024)}MB"
        )
    
    # Generate unique filename
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = PROFILE_UPLOAD_DIR / unique_filename
    
    # Save file
    try:
        with open(file_path, "wb") as buffer:
            buffer.write(file_content)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save file"
        )
    
    # Update user's profile picture URL
    profile_picture_url = f"/uploads/profile_pictures/{unique_filename}"
    
    # Remove old profile picture if exists
    if current_user.profile_picture_url:
        old_file_path = Path(".") / current_user.profile_picture_url.lstrip("/")
        if old_file_path.exists():
            try:
                old_file_path.unlink()
            except:
                pass  # Ignore errors when deleting old file
    
    # Update user in database
    from app.schemas import UserUpdate
    user_update = UserUpdate(profile_picture_url=profile_picture_url)
    updated_user = crud.update_user(db, user_id=current_user.id, user_update=user_update)
    
    return {
        "message": "Profile picture uploaded successfully",
        "profile_picture_url": profile_picture_url,
        "user": updated_user
    }


@router.delete("/profile-picture")
def delete_profile_picture(
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Delete the current user's profile picture."""
    
    if not current_user.profile_picture_url:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No profile picture to delete"
        )
    
    # Remove file from filesystem
    file_path = Path(".") / current_user.profile_picture_url.lstrip("/")
    if file_path.exists():
        try:
            file_path.unlink()
        except Exception as e:
            # Continue even if file deletion fails
            pass
    
    # Update user in database
    from app.schemas import UserUpdate
    user_update = UserUpdate(profile_picture_url=None)
    updated_user = crud.update_user(db, user_id=current_user.id, user_update=user_update)
    
    return {
        "message": "Profile picture deleted successfully",
        "user": updated_user
    }


@router.post("/movie-poster")
async def upload_movie_poster(
    file: UploadFile = File(...),
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Upload a movie poster image. Requires admin privileges."""
    
    # Check if user is admin
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can upload movie posters"
        )
    
    # Validate file extension
    file_extension = Path(file.filename).suffix.lower()
    if file_extension not in IMAGE_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type not allowed. Allowed types: {', '.join(IMAGE_EXTENSIONS)}"
        )
    
    # Validate file size
    file_content = await file.read()
    if len(file_content) > MAX_IMAGE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File too large. Maximum size: {MAX_IMAGE_SIZE // (1024*1024)}MB"
        )
    
    # Generate unique filename
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = MOVIE_POSTER_DIR / unique_filename
    
    # Save file
    with open(file_path, "wb") as buffer:
        buffer.write(file_content)
    
    # Generate URL for the uploaded file
    poster_url = f"/uploads/movie_posters/{unique_filename}"
    
    return {
        "message": "Movie poster uploaded successfully",
        "poster_url": poster_url,
        "filename": unique_filename
    }


@router.post("/movie-trailer")
async def upload_movie_trailer(
    file: UploadFile = File(...),
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Upload a movie trailer video. Requires admin privileges."""
    
    # Check if user is admin
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can upload movie trailers"
        )
    
    # Validate file extension
    file_extension = Path(file.filename).suffix.lower()
    if file_extension not in VIDEO_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type not allowed. Allowed types: {', '.join(VIDEO_EXTENSIONS)}"
        )
    
    # Validate file size
    file_content = await file.read()
    if len(file_content) > MAX_VIDEO_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File too large. Maximum size: {MAX_VIDEO_SIZE // (1024*1024)}MB"
        )
    
    # Generate unique filename
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = MOVIE_TRAILER_DIR / unique_filename
    
    # Save file
    with open(file_path, "wb") as buffer:
        buffer.write(file_content)
    
    # Generate URL for the uploaded file
    trailer_url = f"/uploads/movie_trailers/{unique_filename}"
    
    return {
        "message": "Movie trailer uploaded successfully",
        "trailer_url": trailer_url,
        "filename": unique_filename
    }