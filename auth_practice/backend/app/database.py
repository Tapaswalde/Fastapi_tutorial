from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URL="postgresql+psycopg://postgres:postgresql2004@localhost:5432/auth_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base=declarative_base()

# dependency to get a DB session per request and close it afterward

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
    