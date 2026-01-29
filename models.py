"""
Моделі бази даних для обліку обладнання
"""

from sqlalchemy import Column, Integer, String, Float
from database import Base


class Equipment(Base):
    """Модель обладнання"""
    __tablename__ = "equipment"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    type = Column(String)
    department = Column(String)
    max_capacity = Column(Float)
    current_load = Column(Float)
    purchase_cost = Column(Float)
    lifetime_years = Column(Integer)
    status = Column(String)