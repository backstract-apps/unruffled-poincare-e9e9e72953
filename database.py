

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c4fb9ba8899b4cd28f2931b9e053fe7b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM4MTkzNzEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNmZmRmLTgwMDEtNzJiMy1hZjYwLWU1OGM2YjlmZWIzNyJdfSwicnciOnsibnMiOlsiMDE5Y2ZmZGYtODAwMS03MmIzLWFmNjAtZTU4YzZiOWZlYjM3Il19fSwicmlkIjoiYWI0ZTdkMGItMGQ3NC00NDc3LThjNTQtZTlhOGUwN2EzY2E4In0.2Fuu2BoGRuBNU10qeDjVpP8-C3ZhvS_uqAsh5GEpBmImjNlVlcm4syqh79SPE_DIKRqpjIA_Jpmi2bypv8bBBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

