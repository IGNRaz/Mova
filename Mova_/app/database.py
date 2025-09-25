from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from decouple import config
import os

# Database URL - can be configured via environment variables
DATABASE_URL = config(
    "DATABASE_URL", 
    default="mysql+pymysql://root:123@127.0.0.1:3306/mova_db"
)

# For SQLite (development/testing)
# DATABASE_URL = "sqlite:///./mova.db"

engine = create_engine(
    DATABASE_URL,
    # For MySQL/MariaDB
    pool_pre_ping=True,
    pool_recycle=300
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create tables
def create_tables():
    from app.models import Base
    Base.metadata.create_all(bind=engine)