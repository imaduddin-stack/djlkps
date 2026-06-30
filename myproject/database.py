from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Menggunakan SQLite sebagai database
DATABASE_URL = "sqlite:///db.sqlite3"

# Membuat SQLAlchemy Engine
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Membuat Session lokal untuk digunakan pada request
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base untuk Model SQLAlchemy
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
