from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class CarBase(BaseModel):
    brand: Optional[str]
    model: Optional[str]
    year: Optional[int]
    mileage: Optional[int]
    price: Optional[int]
    engine_volume: Optional[float]
    transmission: Optional[str]
    fuel_type: Optional[str]
    color: Optional[str]
    body_type: Optional[str]
    drive_type: Optional[str]
    photos: Optional[str]
    description: Optional[str]
    url: Optional[str]

class CarOut(CarBase):
    id: int
    source_id: Optional[str]
    created_at: Optional[datetime]

    class Config:
        from_attributes = True

class CarList(BaseModel):
    total: int
    page: int
    page_size: int
    items: List[CarOut]

class Token(BaseModel):
    access_token: str
    token_type: str

class LoginRequest(BaseModel):
    username: str
    password: str
