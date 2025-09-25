from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


# User Schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr
    full_name: Optional[str] = None
    profile_picture_url: Optional[str] = None
    bio: Optional[str] = None
    favorite_genres: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    country: Optional[str] = None
    phone_number: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    profile_picture_url: Optional[str] = None
    bio: Optional[str] = None
    favorite_genres: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    country: Optional[str] = None
    phone_number: Optional[str] = None


class User(UserBase):
    id: int
    is_active: bool
    is_admin: bool
    is_banned: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Genre Schemas
class GenreBase(BaseModel):
    name: str
    description: Optional[str] = None


class GenreCreate(GenreBase):
    pass


class Genre(GenreBase):
    id: int

    class Config:
        from_attributes = True


# Actor Schemas
class ActorBase(BaseModel):
    name: str
    image_url: Optional[str] = None


class ActorCreate(ActorBase):
    pass


class Actor(ActorBase):
    id: int

    class Config:
        from_attributes = True


# Studio Schemas
class StudioBase(BaseModel):
    name: str


class StudioCreate(StudioBase):
    pass


class Studio(StudioBase):
    id: int

    class Config:
        from_attributes = True


# Movie Schemas
class MovieBase(BaseModel):
    title: str
    description: Optional[str] = None
    release_date: Optional[datetime] = None
    duration: Optional[int] = None
    rating: Optional[float] = 0.0
    poster_url: Optional[str] = None
    trailer_url: Optional[str] = None
    video_file_path: Optional[str] = None


class MovieCreate(MovieBase):
    poster_url: Optional[str] = None
    trailer_url: Optional[str] = None
    video_file_path: Optional[str] = None
    genre_ids: Optional[List[int]] = None
    actor_ids: Optional[List[int]] = None
    studio_ids: Optional[List[int]] = None


class MovieUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    release_date: Optional[datetime] = None
    duration: Optional[int] = None
    rating: Optional[float] = None
    poster_url: Optional[str] = None
    trailer_url: Optional[str] = None
    video_file_path: Optional[str] = None
    genre_ids: Optional[List[int]] = None
    actor_ids: Optional[List[int]] = None
    studio_ids: Optional[List[int]] = None


class Movie(MovieBase):
    id: int
    created_at: datetime
    updated_at: datetime
    genres: List[Genre] = []
    actors: List[Actor] = []
    studios: List[Studio] = []

    class Config:
        from_attributes = True


# Favorite Schemas
class FavoriteBase(BaseModel):
    movie_id: int


class FavoriteCreate(FavoriteBase):
    pass


class Favorite(FavoriteBase):
    id: int
    user_id: int
    created_at: datetime
    movie: Movie

    class Config:
        from_attributes = True


# Review Schemas
class ReviewBase(BaseModel):
    movie_id: int
    rating: float  # 1-10 scale
    comment: Optional[str] = None


class ReviewCreate(ReviewBase):
    pass


class ReviewUpdate(BaseModel):
    rating: Optional[float] = None
    comment: Optional[str] = None


class Review(ReviewBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    user: User
    movie: Movie

    class Config:
        from_attributes = True


# Authentication Schemas
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None


class UserLogin(BaseModel):
    username: str
    password: str


# Response Schemas
class MovieList(BaseModel):
    movies: List[Movie]
    total: int
    page: int
    per_page: int


class FavoriteList(BaseModel):
    favorites: List[Favorite]
    total: int