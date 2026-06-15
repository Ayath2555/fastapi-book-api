from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base ,Session
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

Base = declarative_base()

def get_db():
    with Session(engine) as session:
        yield session