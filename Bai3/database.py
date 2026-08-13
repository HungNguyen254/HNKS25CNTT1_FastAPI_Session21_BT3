from sqlalchemy.orm import sessionmaker, Session, declarative_base
from sqlalchemy import create_engine
DATABASE_URL = "mysql+pymysql://root:25042006@localhost:3306/Bai3"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base = declarative_base()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()