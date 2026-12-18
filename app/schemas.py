
from pydantic import BaseModel, ConfigDict
from decimal import Decimal
from typing import Optional


class PropertyResponse(BaseModel):
    id: int
    title: str
    property_type: str
    city: str
    state: str
    price: Decimal
    bedrooms: Optional[int] = None
    bathrooms: Optional[int] = None
    area_sqft: Optional[Decimal] = None
    status: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
