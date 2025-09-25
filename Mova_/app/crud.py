from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List, Optional
from app import models, schemas
from app.auth import get_password_hash


# User CRUD operations
def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password,
        full_name=user.full_name,
        profile_picture_url=user.profile_picture_url,
        bio=user.bio,
        favorite_genres=user.favorite_genres,
        date_of_birth=user.date_of_birth,
        country=user.country,
        phone_number=user.phone_number
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate):
    """Update user information."""
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        return None
    
    update_data = user_update.dict(exclude_unset=True)
    
    # Remove password from update_data if present (should be handled separately)
    if "password" in update_data:
        update_data.pop("password")
    
    for field, value in update_data.items():
        setattr(db_user, field, value)
    
    db.commit()
    db.refresh(db_user)
    return db_user


def get_users(db: Session, skip: int = 0, limit: int = 100):
    """Get all users (admin function)."""
    return db.query(models.User).offset(skip).limit(limit).all()


def delete_user(db: Session, user_id: int):
    """Delete a user (admin function)."""
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
        return True
    return False


# Movie CRUD operations
def get_movie(db: Session, movie_id: int):
    return db.query(models.Movie).filter(models.Movie.id == movie_id).first()


def get_movies(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Movie).offset(skip).limit(limit).all()


def search_movies(db: Session, query: str, skip: int = 0, limit: int = 100):
    return db.query(models.Movie).filter(
        models.Movie.title.contains(query)
    ).offset(skip).limit(limit).all()


def create_movie(db: Session, movie: schemas.MovieCreate):
    db_movie = models.Movie(
        title=movie.title,
        description=movie.description,
        release_date=movie.release_date,
        duration=movie.duration,
        rating=movie.rating,
        poster_url=movie.poster_url,
        trailer_url=movie.trailer_url,
        video_file_path=movie.video_file_path
    )
    
    # Add genres
    if movie.genre_ids:
        genres = db.query(models.Genre).filter(models.Genre.id.in_(movie.genre_ids)).all()
        db_movie.genres = genres
    
    # Add actors
    if movie.actor_ids:
        actors = db.query(models.Actor).filter(models.Actor.id.in_(movie.actor_ids)).all()
        db_movie.actors = actors
    
    # Add studios
    if movie.studio_ids:
        studios = db.query(models.Studio).filter(models.Studio.id.in_(movie.studio_ids)).all()
        db_movie.studios = studios
    
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie


def update_movie(db: Session, movie_id: int, movie_update: schemas.MovieUpdate):
    db_movie = db.query(models.Movie).filter(models.Movie.id == movie_id).first()
    if not db_movie:
        return None
    
    update_data = movie_update.dict(exclude_unset=True)
    
    # Handle many-to-many relationships
    if "genre_ids" in update_data:
        genre_ids = update_data.pop("genre_ids")
        if genre_ids is not None:
            genres = db.query(models.Genre).filter(models.Genre.id.in_(genre_ids)).all()
            db_movie.genres = genres
    
    if "actor_ids" in update_data:
        actor_ids = update_data.pop("actor_ids")
        if actor_ids is not None:
            actors = db.query(models.Actor).filter(models.Actor.id.in_(actor_ids)).all()
            db_movie.actors = actors
    
    if "studio_ids" in update_data:
        studio_ids = update_data.pop("studio_ids")
        if studio_ids is not None:
            studios = db.query(models.Studio).filter(models.Studio.id.in_(studio_ids)).all()
            db_movie.studios = studios
    
    # Update other fields
    for field, value in update_data.items():
        setattr(db_movie, field, value)
    
    db.commit()
    db.refresh(db_movie)
    return db_movie


def delete_movie(db: Session, movie_id: int):
    db_movie = db.query(models.Movie).filter(models.Movie.id == movie_id).first()
    if db_movie:
        db.delete(db_movie)
        db.commit()
        return True
    return False


# Favorite CRUD operations
def get_user_favorites(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Favorite).filter(
        models.Favorite.user_id == user_id
    ).offset(skip).limit(limit).all()


def get_favorite(db: Session, user_id: int, movie_id: int):
    return db.query(models.Favorite).filter(
        and_(models.Favorite.user_id == user_id, models.Favorite.movie_id == movie_id)
    ).first()


def create_favorite(db: Session, user_id: int, movie_id: int):
    # Check if favorite already exists
    existing_favorite = get_favorite(db, user_id, movie_id)
    if existing_favorite:
        return existing_favorite
    
    db_favorite = models.Favorite(user_id=user_id, movie_id=movie_id)
    db.add(db_favorite)
    db.commit()
    db.refresh(db_favorite)
    return db_favorite


def delete_favorite(db: Session, user_id: int, movie_id: int):
    db_favorite = get_favorite(db, user_id, movie_id)
    if db_favorite:
        db.delete(db_favorite)
        db.commit()
        return True
    return False


def is_movie_favorited(db: Session, user_id: int, movie_id: int) -> bool:
    favorite = get_favorite(db, user_id, movie_id)
    return favorite is not None


# Genre CRUD operations
def get_genres(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Genre).offset(skip).limit(limit).all()


def get_genre(db: Session, genre_id: int):
    return db.query(models.Genre).filter(models.Genre.id == genre_id).first()


def create_genre(db: Session, genre: schemas.GenreCreate):
    # Check if genre already exists
    existing_genre = db.query(models.Genre).filter(models.Genre.name == genre.name).first()
    if existing_genre:
        return existing_genre
    
    db_genre = models.Genre(name=genre.name, description=genre.description)
    db.add(db_genre)
    db.commit()
    db.refresh(db_genre)
    return db_genre


# Actor CRUD operations
def get_actors(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Actor).offset(skip).limit(limit).all()


def get_actor(db: Session, actor_id: int):
    return db.query(models.Actor).filter(models.Actor.id == actor_id).first()


def create_actor(db: Session, actor: schemas.ActorCreate):
    # Check if actor already exists
    existing_actor = db.query(models.Actor).filter(models.Actor.name == actor.name).first()
    if existing_actor:
        return existing_actor
    
    db_actor = models.Actor(name=actor.name, image_url=actor.image_url)
    db.add(db_actor)
    db.commit()
    db.refresh(db_actor)
    return db_actor


# Studio CRUD operations
def get_studios(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Studio).offset(skip).limit(limit).all()


def get_studio(db: Session, studio_id: int):
    return db.query(models.Studio).filter(models.Studio.id == studio_id).first()


def create_studio(db: Session, studio: schemas.StudioCreate):
    # Check if studio already exists
    existing_studio = db.query(models.Studio).filter(models.Studio.name == studio.name).first()
    if existing_studio:
        return existing_studio
    
    db_studio = models.Studio(name=studio.name)
    db.add(db_studio)
    db.commit()
    db.refresh(db_studio)
    return db_studio


# Review CRUD operations
def get_movie_reviews(db: Session, movie_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Review).filter(
        models.Review.movie_id == movie_id
    ).offset(skip).limit(limit).all()


def get_user_reviews(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Review).filter(
        models.Review.user_id == user_id
    ).offset(skip).limit(limit).all()


def create_review(db: Session, review: schemas.ReviewCreate, user_id: int):
    db_review = models.Review(
        user_id=user_id,
        movie_id=review.movie_id,
        rating=review.rating,
        comment=review.comment
    )
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review