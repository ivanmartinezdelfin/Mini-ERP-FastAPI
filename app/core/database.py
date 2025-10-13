from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, scoped_session
from app.core.setting import setting

class Base(DeclarativeBase):
    pass

engine = create_engine(setting.DATABASE_URL, pool_pre_ping=True, future=True)
SessionLocal = scoped_session(sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True))

def get_db():
    db = SessionLocal()
    try: 
        yield db
    finally:
        db.close()