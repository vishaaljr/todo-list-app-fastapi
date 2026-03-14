from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker ,declarative_base

database_url = "postgresql://postgres:1234@localhost:5432/todoapp"
engine = create_engine(database_url)

SessionLocal = sessionmaker(autoflush=False,
                            autocommit=False,
                            bind=engine)


base = declarative_base()

def getdb():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()





