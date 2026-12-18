
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc, and_, or_

from app.database import SessionLocal
from app.models import Property
from app.schemas import PropertyResponse

router = APIRouter(prefix="/properties", tags=["Properties"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[PropertyResponse])
def search_properties(
    city: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    bedrooms: int | None = None,
    property_type: str | None = None,
    sort_by: str = Query("id", pattern="^id$"),
    cursor: int | None = Query(None, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    query = db.query(Property)

    if city:
        query = query.filter(Property.city == city.strip())

    if min_price is not None:
        query = query.filter(Property.price >= min_price)

    if max_price is not None:
        query = query.filter(Property.price <= max_price)

    if bedrooms is not None:
        query = query.filter(Property.bedrooms == bedrooms)

    if property_type:
        query = query.filter(Property.property_type == property_type)

    if cursor is not None:
        query = query.filter(Property.id > cursor)

    return query.order_by(asc(Property.id)).limit(limit).all()
