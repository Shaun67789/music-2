import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import config

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
default_db_url = f"sqlite:///{os.path.join(BASE_DIR, 'musicbot.db')}"
SQLALCHEMY_DATABASE_URL = config.DATABASE_URL if config.DATABASE_URL else default_db_url

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in SQLALCHEMY_DATABASE_URL else {}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
