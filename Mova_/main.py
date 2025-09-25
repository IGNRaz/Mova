from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
import os

from app.database import create_tables, get_db
from app.routers import auth, movies, favorites, genres, actors, studios, admin, upload

# Create database tables
create_tables()

# Initialize FastAPI app
app = FastAPI(
    title="Mova - Movie Application API",
    description="A comprehensive movie application API with user authentication, favorites, and movie management",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/v1")
app.include_router(movies.router, prefix="/api/v1")
app.include_router(favorites.router, prefix="/api/v1")
app.include_router(genres.router, prefix="/api/v1")
app.include_router(actors.router, prefix="/api/v1")
app.include_router(studios.router, prefix="/api/v1")
app.include_router(admin.router, prefix="/api/v1")
app.include_router(upload.router, prefix="/api/v1")

# Mount static files for serving uploaded images
os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


@app.get("/")
def read_root():
    """Root endpoint with API information."""
    return {
        "message": "Welcome to Mova - Movie Application API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    """Health check endpoint."""
    return {"status": "healthy", "database": "connected"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)