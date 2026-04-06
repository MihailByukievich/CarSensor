from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
from typing import Optional
from app.database import get_db
from app.models import Car
from app.schemas import CarList, CarOut
from app.auth import verify_token

router = APIRouter(prefix="/cars", tags=["cars"])

SORT_FIELDS = {
    "price": Car.price, "year": Car.year,
    "mileage": Car.mileage, "created_at": Car.created_at,
}

@router.get("", response_model=CarList, dependencies=[Depends(verify_token)])
def get_cars(
    db: Session = Depends(get_db),
    brand: Optional[str] = Query(None),
    model: Optional[str] = Query(None),
    year_min: Optional[int] = Query(None),
    year_max: Optional[int] = Query(None),
    price_min: Optional[int] = Query(None),
    price_max: Optional[int] = Query(None),
    mileage_max: Optional[int] = Query(None),
    transmission: Optional[str] = Query(None),
    fuel_type: Optional[str] = Query(None),
    body_type: Optional[str] = Query(None),
    sort_by: str = Query("created_at"),
    sort_order: str = Query("desc"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
):
    q = db.query(Car)

    if brand:
        q = q.filter(Car.brand.ilike(f"%{brand}%"))
    if model:
        q = q.filter(Car.model.ilike(f"%{model}%"))
    if year_min:
        q = q.filter(Car.year >= year_min)
    if year_max:
        q = q.filter(Car.year <= year_max)
    if price_min:
        q = q.filter(Car.price >= price_min)
    if price_max:
        q = q.filter(Car.price <= price_max)
    if mileage_max:
        q = q.filter(Car.mileage <= mileage_max)
    if transmission:
        q = q.filter(Car.transmission.ilike(f"%{transmission}%"))
    if fuel_type:
        q = q.filter(Car.fuel_type.ilike(f"%{fuel_type}%"))
    if body_type:
        q = q.filter(Car.body_type.ilike(f"%{body_type}%"))

    total = q.count()

    sort_col = SORT_FIELDS.get(sort_by, Car.created_at)
    q = q.order_by(desc(sort_col) if sort_order == "desc" else asc(sort_col))
    items = q.offset((page - 1) * page_size).limit(page_size).all()

    return CarList(total=total, page=page, page_size=page_size, items=items)

@router.get("/{car_id}", response_model=CarOut, dependencies=[Depends(verify_token)])
def get_car(car_id: int, db: Session = Depends(get_db)):
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Car not found")
    return car
