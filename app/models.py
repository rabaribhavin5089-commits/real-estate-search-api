
from sqlalchemy import Column, BigInteger, String, Text
from sqlalchemy import DECIMAL, Integer, TIMESTAMP, text
from app.database import Base
from sqlalchemy import (
    Column, BigInteger, String, Text,
    DECIMAL, Integer, TIMESTAMP, text,
    Index
)


class Property(Base):
    __tablename__ = "properties"

    id = Column(BigInteger, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    property_type = Column(String(100), nullable=False)
    city = Column(String(100), nullable=False)
    state = Column(String(100), nullable=False)
    price = Column(DECIMAL(15, 2), nullable=False)
    bedrooms = Column(Integer, default=0)
    bathrooms = Column(Integer, default=0)
    area_sqft = Column(DECIMAL(12, 2))
    status = Column(String(50), default="Available")
    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )
    updated_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP")
    )

    __table_args__ = (
        Index("idx_city_price", "city", "price"),
        Index("idx_city_bedrooms", "city", "bedrooms"),
        Index("idx_property_type", "property_type"),
        Index("idx_status", "status"),
    )


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
