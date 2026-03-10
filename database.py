from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Gunakan database SQLite
SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db" 

# Engine: Membuat koneksi ke SQLite 
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# SessionLocal: Pabrik untuk membuat sesi database baru 
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base: Kelas dasar untuk mendefinisikan model ORM 
Base = declarative_base()