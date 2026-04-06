from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from sqlalchemy.sql import func
from app.database import Base

class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)
    source_id = Column(String, unique=True, index=True)
    brand = Column(String, index=True)
    model = Column(String, index=True)
    year = Column(Integer, index=True)
    mileage = Column(Integer)
    price = Column(Integer, index=True)
    engine_volume = Column(Float)
    transmission = Column(String)
    fuel_type = Column(String)
    color = Column(String)
    body_type = Column(String)
    drive_type = Column(String)
    photos = Column(Text)  # JSON строка со списком URL
    description = Column(Text)
    url = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
