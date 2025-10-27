# app/routers/bikes.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List

from app.database import get_session
from app.models import Bike
from app.security import get_current_user

router = APIRouter()

@router.get("/", response_model=List[Bike])
def list_bikes(session: Session = Depends(get_session)):
    return session.exec(select(Bike)).all()

@router.get("/{bike_id}", response_model=Bike)
def get_bike(bike_id: int, session: Session = Depends(get_session)):
    bike = session.get(Bike, bike_id)
    if not bike:
        raise HTTPException(status_code=404, detail="Bike not found")
    return bike

@router.post("/", response_model=Bike, status_code=201)
def create_bike(bike: Bike, current_user = Depends(get_current_user), session: Session = Depends(get_session)):
    session.add(bike)
    session.commit()
    session.refresh(bike)
    return bike

@router.put("/{bike_id}", response_model=Bike)
def update_bike(bike_id: int, bike_in: Bike, current_user = Depends(get_current_user), session: Session = Depends(get_session)):
    bike = session.get(Bike, bike_id)
    if not bike:
        raise HTTPException(status_code=404, detail="Bike not found")
    bike.make = bike_in.make
    bike.model = bike_in.model
    bike.year = bike_in.year
    bike.price = bike_in.price
    session.add(bike)
    session.commit()
    session.refresh(bike)
    return bike

@router.delete("/{bike_id}", status_code=204)
def delete_bike(bike_id: int, current_user = Depends(get_current_user), session: Session = Depends(get_session)):
    bike = session.get(Bike, bike_id)
    if not bike:
        raise HTTPException(status_code=404, detail="Bike not found")
    session.delete(bike)
    session.commit()
    return {"ok": True}
