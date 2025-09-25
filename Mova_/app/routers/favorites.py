from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import crud, schemas, models
from app.database import get_db
from app.auth import get_current_active_user

router = APIRouter(prefix="/favorites", tags=["favorites"])


@router.get("/", response_model=List[schemas.Favorite])
def get_user_favorites(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user)
):
    """Get current user's favorite movies."""
    favorites = crud.get_user_favorites(db, user_id=current_user.id, skip=skip, limit=limit)
    return favorites


@router.post("/{movie_id}", response_model=schemas.Favorite)
def add_movie_to_favorites(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user)
):
    """Add a movie to user's favorites."""
    # Check if movie exists
    movie = crud.get_movie(db, movie_id=movie_id)
    if not movie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movie not found"
        )
    
    # Check if already favorited
    existing_favorite = crud.get_favorite(db, user_id=current_user.id, movie_id=movie_id)
    if existing_favorite:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Movie is already in favorites"
        )
    
    favorite = crud.create_favorite(db, user_id=current_user.id, movie_id=movie_id)
    return favorite


@router.delete("/{movie_id}")
def remove_movie_from_favorites(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user)
):
    """Remove a movie from user's favorites."""
    success = crud.delete_favorite(db, user_id=current_user.id, movie_id=movie_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movie not found in favorites"
        )
    return {"message": "Movie removed from favorites successfully"}


@router.get("/{movie_id}/check")
def check_if_movie_is_favorited(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user)
):
    """Check if a movie is in user's favorites."""
    is_favorited = crud.is_movie_favorited(db, user_id=current_user.id, movie_id=movie_id)
    return {"is_favorited": is_favorited}