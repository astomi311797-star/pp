from sqlalchemy import create_engine 
from sqlalchemy.ext.declarative import declarative_base 
from sqlalchemy.orm import sessionmaker 


# DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/training" 
DATABASE_URL = "postgresql+psycopg2://postgresql://demo_a6vx_user:FcVL9Nmqv6uidRqgodmXchTG6wr3JQo2@dpg-dc4s5lmi0phs73bdumv0-a.ohio-postgres.render.com/demo_a6vx"
engine = create_engine(DATABASE_URL) 
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) 
Base = declarative_base() 

def get_db(): 
    db = SessionLocal() 
    try: 
        yield db 
    finally: 
        db.close() 
