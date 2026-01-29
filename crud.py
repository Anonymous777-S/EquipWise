"""
Модуль для роботи з даними в базі даних (CRUD операції)
"""

from sqlalchemy.orm import Session
from models import Equipment
from schemas import EquipmentCreate


def get_equipment(db: Session, skip: int = 0, limit: int = 100):
    """Отримати список обладнання"""
    return db.query(Equipment).offset(skip).limit(limit).all()


def get_equipment_by_id(db: Session, equipment_id: int):
    """Отримати обладнання за ID"""
    return db.query(Equipment).filter(Equipment.id == equipment_id).first()


def create_equipment(db: Session, equipment: EquipmentCreate):
    """Створити нове обладнання"""
    db_equipment = Equipment(**equipment.dict())
    db.add(db_equipment)
    db.commit()
    db.refresh(db_equipment)
    return db_equipment


def seed_database(db: Session):
    """Заповнити базу даних тестовими даними"""
    # Перевірка, чи таблиця порожня
    if db.query(Equipment).first() is None:
        # Створення тестових записів
        test_equipment = [
            Equipment(
                name="Принтер HP LaserJet",
                type="Принтер",
                department="Адміністрація",
                max_capacity=1000.0,
                current_load=500.0,
                purchase_cost=250.0,
                lifetime_years=5,
                status="Активний"
            ),
            Equipment(
                name="Сканер Canon",
                type="Сканер",
                department="Бухгалтерія",
                max_capacity=500.0,
                current_load=200.0,
                purchase_cost=150.0,
                lifetime_years=3,
                status="Активний"
            )
        ]
        
        # Додавання тестових записів
        db.add_all(test_equipment)
        db.commit()