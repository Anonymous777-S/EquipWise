"""
Головний файл FastAPI додатку для обліку обладнання
"""

from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List

# Імпорти локальних модулів
from database import engine, get_db
from models import Base, Equipment
from schemas import Equipment as EquipmentSchema, EquipmentCreate
from crud import get_equipment, create_equipment, seed_database

# Створення таблиць в базі даних
Base.metadata.create_all(bind=engine)

# Створення FastAPI додатку
app = FastAPI(title="EquipWise - Система обліку обладнання")

# Підключення статичних файлів (CSS та зображення)
app.mount("/page1", StaticFiles(directory="page1"), name="page1")
app.mount("/page2", StaticFiles(directory="page2"), name="page2")
app.mount("/page3", StaticFiles(directory="page3"), name="page3")
app.mount("/page4", StaticFiles(directory="page4"), name="page4")
app.mount("/pictures", StaticFiles(directory="pictures"), name="pictures")

# Налаштування Jinja2 для рендерингу HTML
templates = Jinja2Templates(directory=".")


@app.on_event("startup")
async def startup_event():
    """Функція, що виконується при старті додатку"""
    # Створення сесії для роботи з базою даних
    db = next(get_db())
    # Заповнення бази даних тестовими записами
    seed_database(db)


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request, db: Session = Depends(get_db)):
    """Головна сторінка зі списком обладнання"""
    # Отримання списку обладнання з бази даних
    equipments = get_equipment(db)
    # Рендеринг HTML сторінки з даними
    return templates.TemplateResponse("page1/index.html", {"request": request, "equipments": equipments})


@app.get("/equipment", response_class=HTMLResponse)
async def equipment_page(request: Request, db: Session = Depends(get_db)):
    """Сторінка з детальною інформацією про обладнання"""
    # Отримання списку обладнання з бази даних
    equipments = get_equipment(db)
    # Рендеринг HTML сторінки з даними
    return templates.TemplateResponse("page2/equipment.html", {"request": request, "equipments": equipments})


@app.get("/analytics", response_class=HTMLResponse)
async def analytics_page(request: Request, db: Session = Depends(get_db)):
    """Сторінка з аналітикою обладнання"""
    # Отримання списку обладнання з бази даних
    equipments = get_equipment(db)
    # Рендеринг HTML сторінки з даними
    return templates.TemplateResponse("page3/analytics.html", {"request": request, "equipments": equipments})


@app.get("/about", response_class=HTMLResponse)
async def about_page(request: Request, db: Session = Depends(get_db)):
    """Сторінка про додаток"""
    # Отримання списку обладнання з бази даних
    equipments = get_equipment(db)
    # Рендеринг HTML сторінки з даними
    return templates.TemplateResponse("page4/about.html", {"request": request, "equipments": equipments})


@app.get("/api/equipment", response_model=List[EquipmentSchema])
async def read_equipment(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """API endpoint для отримання списку обладнання у форматі JSON"""
    equipments = get_equipment(db, skip=skip, limit=limit)
    return equipments


@app.post("/api/equipment", response_model=EquipmentSchema)
async def create_new_equipment(equipment: EquipmentCreate, db: Session = Depends(get_db)):
    """API endpoint для створення нового обладнання"""
    return create_equipment(db=db, equipment=equipment)


if __name__ == "__main__":
    import uvicorn
    # Запуск додатку на локальному сервері
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)