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




class ParkingLots(Base):
    __tablename__ = 'parking_lots'
    lot_id = Column(Integer, primary_key=True, autoincrement=True )
    lot_name = Column(String, primary_key=False, autoincrement=True )
    total_slots = Column(Integer, primary_key=False )
    available_slots = Column(Integer, primary_key=False )
    location = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )
    updated_at = Column(DateTime, primary_key=False, autoincrement=True )


class ParkingRecords(Base):
    __tablename__ = 'parking_records'
    record_id = Column(Integer, primary_key=True, autoincrement=True )
    lot_id = Column(Integer, primary_key=False )
    vehicle_id = Column(Integer, primary_key=False )
    entry_time = Column(DateTime, primary_key=False, autoincrement=True )
    exit_time = Column(DateTime, primary_key=False, autoincrement=True )
    slot_number = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False, autoincrement=True )


class Vehicles(Base):
    __tablename__ = 'vehicles'
    vehicle_id = Column(Integer, primary_key=True, autoincrement=True )
    vehicle_number = Column(String, primary_key=False, autoincrement=True )
    owner_name = Column(String, primary_key=False, autoincrement=True )
    vehicle_type = Column(String, primary_key=False, autoincrement=True )
    contact_number = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )


class Users(Base):
    __tablename__ = 'users'
    user_id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False, autoincrement=True )
    password = Column(String, primary_key=False, autoincrement=True )
    role = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )


