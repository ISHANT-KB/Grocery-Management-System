from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

URL_DB = os.getenv("DATABASE_URL")
if not URL_DB:
    raise RuntimeError("DATABASE_URL is not set. Add it in backend/.env")

engine = create_engine(URL_DB)

Base = declarative_base()


        
