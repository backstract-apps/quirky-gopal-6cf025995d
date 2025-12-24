

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5b9c5f4005bb4e9b9f50d99d4c504059-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1OTI2MTAsInAiOnsicm9hIjp7Im5zIjpbImJmYWYzMDBkLTA2ZmQtNDBlMC05NjU4LTYzODQzMTg0YzNkOSJdfSwicnciOnsibnMiOlsiYmZhZjMwMGQtMDZmZC00MGUwLTk2NTgtNjM4NDMxODRjM2Q5Il19fSwicmlkIjoiOTE1ZjFiNzEtOWJmYS00NjJlLThmMmQtYzJlMzA0YTA2YjIxIn0.40bc4mXWR6RbrgygW6HB0ZiyqV2fAadGv9EuxUAEXijpMfJ2ayQyeN3wzPfQjZUyeWex1o5D7kWm2oY46DGsAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

