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
    
    @property
    def load_percent(self):
        """Розрахунок відсотка навантаження"""
        if self.max_capacity > 0:
            return (self.current_load / self.max_capacity) * 100
        return 0
    
    @property
    def load_status(self):
        """Визначення статусу навантаження"""
        load_percent = self.load_percent
        if load_percent < 50:
            return "Недовантажений"
        elif 50 <= load_percent <= 80:
            return "Використовується"
        else:
            return "Перевантажений"
