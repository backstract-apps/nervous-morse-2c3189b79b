from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Products(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True, autoincrement=True )
    sku = Column(String, primary_key=False )
    name = Column(String, primary_key=False )
    unit_price = Column(Float, primary_key=False )
    cas_number = Column(String, primary_key=False )
    purity_percent = Column(Float, primary_key=False )


class Inventory(Base):
    __tablename__ = 'inventory'
    product_id = Column(Integer, primary_key=True )
    current_stock_level = Column(Integer, primary_key=False )
    batch_id = Column(String, primary_key=False )
    coa_document_url = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Orders(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    total_amount = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    tracking_number = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class OrderItems(Base):
    __tablename__ = 'order_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    order_id = Column(Integer, primary_key=False )
    product_id = Column(Integer, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    unit_price_at_purchase = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


