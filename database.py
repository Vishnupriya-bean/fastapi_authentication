from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
url="sqlite:///test.db"
engine=create_engine(url)
sessionlocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
def get_db():
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()