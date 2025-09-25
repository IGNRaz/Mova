from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, schemas, models
from app.database import get_db
from app.auth import get_current_admin_user

router = APIRouter(prefix="/studios", tags=["studios"])


@router.get("/", response_model=List[schemas.Studio])
def read_studios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all studios."""
    studios = crud.get_studios(db, skip=skip, limit=limit)
    return studios


@router.get("/{studio_id}", response_model=schemas.Studio)
def read_studio(studio_id: int, db: Session = Depends(get_db)):
    """Get a specific studio by ID."""
    db_studio = crud.get_studio(db, studio_id=studio_id)
    if db_studio is None:
        raise HTTPException(status_code=404, detail="Studio not found")
    return db_studio


@router.post("/", response_model=schemas.Studio)
def create_studio(
    studio: schemas.StudioCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin_user)
):
    """Create a new studio (admin only)."""
    return crud.create_studio(db=db, studio=studio)