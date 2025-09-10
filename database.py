import os
from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

HOST = os.getenv("MYSQL_HOST", "127.0.0.1")
PORT = int(os.getenv("MYSQL_PORT", "3306"))
USER = os.getenv("MYSQL_USERNAME", "root")
PWD  = os.getenv("MYSQL_PASSWORD", "TEJA@GUNA123s")
DB_NAME = "BlogApplication"

URL_DATABASE = (
    f"mysql+pymysql://{quote_plus(USER)}:{quote_plus(PWD)}@{HOST}:{PORT}/"
    f"{quote_plus(DB_NAME)}?charset=utf8mb4"
)

engine = create_engine(URL_DATABASE, pool_pre_ping=True)

# Use a consistent, conventional name
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ❌ was: Base = declarative_base(),  (that trailing comma made it a tuple)
Base = declarative_base()
