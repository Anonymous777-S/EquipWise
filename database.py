"""
Модуль для роботи з базою даних SQLite через SQLAlchemy
"""

from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Створення бази даних SQLite
DATABASE_URL = "sqlite:///equipwise.db"

# Створення двигуна бази даних
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Створення базового класу для моделей
Base = declarative_base()

# Створення сесії для роботи з базою даних
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    """Функція для отримання сесії бази даних"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()