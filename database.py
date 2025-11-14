# database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# URL correta para MySQL usando o driver PyMySQL
DATABASE_URL = "mysql+pymysql://app_user:AppUser#2025@localhost:3306/biblioteca_db"

# Engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

# Sessão
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base
Base = declarative_base()

# Dependência para FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
