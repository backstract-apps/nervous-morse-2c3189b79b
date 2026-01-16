

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ba4d4a623d6541c9b129cd958c2261f0-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg1NDkxMDUsInAiOnsicm9hIjp7Im5zIjpbImIxYTE4ZDk2LTAyYmMtNGMzZi1hMzRiLTRjNGQ1MmNhNGM5ZiJdfSwicnciOnsibnMiOlsiYjFhMThkOTYtMDJiYy00YzNmLWEzNGItNGM0ZDUyY2E0YzlmIl19fSwicmlkIjoiYmJiN2Q1ZjgtMDE1YS00MGQ4LTg3M2UtZTBhZmY4YjAwMzAxIn0.kOUN1Jbkh2Eu_5PH4JGoYn89n5nbJ8x8Tg4A-bErbscBH41fxp3p8Dunm7PZxV-vPotw4JbN1K8usD59JYinDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

