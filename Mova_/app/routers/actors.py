from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, schemas, models
from app.database import get_db
from app.auth import get_current_admin_user

router = APIRouter(prefix="/actors", tags=["actors"])


@router.get("/", response_model=List[schemas.Actor])
def read_actors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all actors."""
    actors = crud.get_actors(db, skip=skip, limit=limit)
    return actors


@router.get("/{actor_id}", response_model=schemas.Actor)
def read_actor(actor_id: int, db: Session = Depends(get_db)):
    """Get a specific actor by ID."""
    db_actor = crud.get_actor(db, actor_id=actor_id)
    if db_actor is None:
        raise HTTPException(status_code=404, detail="Actor not found")
    return db_actor


@router.post("/", response_model=schemas.Actor)
def create_actor(
    actor: schemas.ActorCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin_user)
):
    """Create a new actor (admin only)."""
    return crud.create_actor(db=db, actor=actor)