from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ParkingLots(BaseModel):
    lot_name: str
    total_slots: int
    available_slots: int
    location: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadParkingLots(BaseModel):
    lot_name: str
    total_slots: int
    available_slots: int
    location: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class ParkingRecords(BaseModel):
    lot_id: int
    vehicle_id: int
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    slot_number: int
    status: Optional[Any]=None


class ReadParkingRecords(BaseModel):
    lot_id: int
    vehicle_id: int
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    slot_number: int
    status: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    vehicle_number: str
    owner_name: str
    vehicle_type: Any
    contact_number: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadVehicles(BaseModel):
    vehicle_number: str
    owner_name: str
    vehicle_type: Any
    contact_number: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: str
    password: str
    role: Optional[Any]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    username: str
    password: str
    role: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostVehicles(BaseModel):
    vehicle_number: str = Field(..., max_length=20)
    owner_name: str = Field(..., max_length=100)
    vehicle_type: str = Field(..., max_length=5)
    contact_number: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutVehiclesVehicleId(BaseModel):
    vehicle_id: int = Field(...)
    vehicle_number: str = Field(..., max_length=20)
    owner_name: str = Field(..., max_length=100)
    vehicle_type: str = Field(..., max_length=5)
    contact_number: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostParkingRecords(BaseModel):
    lot_id: int = Field(...)
    vehicle_id: int = Field(...)
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    slot_number: int = Field(...)
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingRecordsRecordId(BaseModel):
    record_id: int = Field(...)
    lot_id: int = Field(...)
    vehicle_id: int = Field(...)
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    slot_number: int = Field(...)
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: str = Field(..., max_length=50)
    password: str = Field(..., max_length=255)
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    lot_name: str = Field(..., max_length=100)
    total_slots: int = Field(...)
    available_slots: int = Field(...)
    location: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutParkingLotsLotId(BaseModel):
    lot_id: int = Field(...)
    lot_name: str = Field(..., max_length=100)
    total_slots: int = Field(...)
    available_slots: int = Field(...)
    location: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: int = Field(...)
    username: str = Field(..., max_length=50)
    password: str = Field(..., max_length=255)
    role: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetVehiclesVehicleIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicles_vehicle_id"""
    vehicle_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteVehiclesVehicleIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicles_vehicle_id"""
    vehicle_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteParkingRecordsRecordIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_records_record_id"""
    record_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteParkingLotsLotIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_lot_id"""
    lot_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetParkingLotsLotIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_lot_id"""
    lot_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetParkingRecordsRecordIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_records_record_id"""
    record_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
