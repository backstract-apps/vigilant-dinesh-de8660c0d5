from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_vehicles_vehicle_id(db: Session, vehicle_id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.vehicle_id == vehicle_id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def get_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    vehicle_number: str = raw_data.vehicle_number
    owner_name: str = raw_data.owner_name
    vehicle_type: str = raw_data.vehicle_type
    contact_number: str = raw_data.contact_number
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "created_at": created_at,
        "owner_name": owner_name,
        "vehicle_type": vehicle_type,
        "contact_number": contact_number,
        "vehicle_number": vehicle_number,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def put_vehicles_vehicle_id(db: Session, raw_data: schemas.PutVehiclesVehicleId):
    vehicle_id: int = raw_data.vehicle_id
    vehicle_number: str = raw_data.vehicle_number
    owner_name: str = raw_data.owner_name
    vehicle_type: str = raw_data.vehicle_type
    contact_number: str = raw_data.contact_number
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.vehicle_id == vehicle_id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "created_at": created_at,
            "owner_name": owner_name,
            "vehicle_id": vehicle_id,
            "vehicle_type": vehicle_type,
            "contact_number": contact_number,
            "vehicle_number": vehicle_number,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def delete_vehicles_vehicle_id(db: Session, vehicle_id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.vehicle_id == vehicle_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def post_parking_records(db: Session, raw_data: schemas.PostParkingRecords):
    lot_id: int = raw_data.lot_id
    vehicle_id: int = raw_data.vehicle_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    slot_number: int = raw_data.slot_number
    status: str = raw_data.status

    record_to_be_added = {
        "lot_id": lot_id,
        "status": status,
        "exit_time": exit_time,
        "entry_time": entry_time,
        "vehicle_id": vehicle_id,
        "slot_number": slot_number,
    }
    new_parking_records = models.ParkingRecords(**record_to_be_added)
    db.add(new_parking_records)
    db.commit()
    db.refresh(new_parking_records)
    parking_records_inserted_record = new_parking_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_inserted_record": parking_records_inserted_record},
    }
    return res


async def put_parking_records_record_id(
    db: Session, raw_data: schemas.PutParkingRecordsRecordId
):
    record_id: int = raw_data.record_id
    lot_id: int = raw_data.lot_id
    vehicle_id: int = raw_data.vehicle_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    slot_number: int = raw_data.slot_number
    status: str = raw_data.status

    query = db.query(models.ParkingRecords)
    query = query.filter(and_(models.ParkingRecords.record_id == record_id))
    parking_records_edited_record = query.first()

    if parking_records_edited_record:
        for key, value in {
            "lot_id": lot_id,
            "status": status,
            "exit_time": exit_time,
            "record_id": record_id,
            "entry_time": entry_time,
            "vehicle_id": vehicle_id,
            "slot_number": slot_number,
        }.items():
            setattr(parking_records_edited_record, key, value)

        db.commit()
        db.refresh(parking_records_edited_record)

        parking_records_edited_record = (
            parking_records_edited_record.to_dict()
            if hasattr(parking_records_edited_record, "to_dict")
            else vars(parking_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_edited_record": parking_records_edited_record},
    }
    return res


async def delete_parking_records_record_id(db: Session, record_id: int):

    query = db.query(models.ParkingRecords)
    query = query.filter(and_(models.ParkingRecords.record_id == record_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_records_deleted = record_to_delete.to_dict()
    else:
        parking_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_deleted": parking_records_deleted},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    password: str = raw_data.password
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "password": password,
        "username": username,
        "created_at": created_at,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    import datetime
    import jwt

    secret_key = """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiYWRtaW4iOnRydWUsImlhdCI6MTUxNjIzOTAyMn0.KMUFsIDTnFmyG3nMiGM6H9FNFUROf3wh7SmqJp-QV30"""
    bs_jwt_payload = {
        "exp": int(
            (
                datetime.datetime.utcnow() + datetime.timedelta(seconds=100000)
            ).timestamp()
        ),
        "data": users_inserted_record,
    }

    jwt_secret_keys = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "jwt_secret_keys": jwt_secret_keys,
            "users_inserted_record": users_inserted_record,
        },
    }
    return res


async def get_parking_records(db: Session):

    query = db.query(models.ParkingRecords)

    parking_records_all = query.all()
    parking_records_all = (
        [new_data.to_dict() for new_data in parking_records_all]
        if parking_records_all
        else parking_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_all": parking_records_all},
    }
    return res


async def post_parking_lots(db: Session, raw_data: schemas.PostParkingLots):
    lot_name: str = raw_data.lot_name
    total_slots: int = raw_data.total_slots
    available_slots: int = raw_data.available_slots
    location: str = raw_data.location
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    record_to_be_added = {
        "location": location,
        "lot_name": lot_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "total_slots": total_slots,
        "available_slots": available_slots,
    }
    new_parking_lots = models.ParkingLots(**record_to_be_added)
    db.add(new_parking_lots)
    db.commit()
    db.refresh(new_parking_lots)
    parking_lots_inserted_record = new_parking_lots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_inserted_record": parking_lots_inserted_record},
    }
    return res


async def put_parking_lots_lot_id(db: Session, raw_data: schemas.PutParkingLotsLotId):
    lot_id: int = raw_data.lot_id
    lot_name: str = raw_data.lot_name
    total_slots: int = raw_data.total_slots
    available_slots: int = raw_data.available_slots
    location: str = raw_data.location
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.lot_id == lot_id))
    parking_lots_edited_record = query.first()

    if parking_lots_edited_record:
        for key, value in {
            "lot_id": lot_id,
            "location": location,
            "lot_name": lot_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "total_slots": total_slots,
            "available_slots": available_slots,
        }.items():
            setattr(parking_lots_edited_record, key, value)

        db.commit()
        db.refresh(parking_lots_edited_record)

        parking_lots_edited_record = (
            parking_lots_edited_record.to_dict()
            if hasattr(parking_lots_edited_record, "to_dict")
            else vars(parking_lots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_edited_record": parking_lots_edited_record},
    }
    return res


async def delete_parking_lots_lot_id(db: Session, lot_id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.lot_id == lot_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_lots_deleted = record_to_delete.to_dict()
    else:
        parking_lots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_deleted": parking_lots_deleted},
    }
    return res


async def get_parking_lots(db: Session):

    query = db.query(models.ParkingLots)

    parking_lots_all = query.all()
    parking_lots_all = (
        [new_data.to_dict() for new_data in parking_lots_all]
        if parking_lots_all
        else parking_lots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_all": parking_lots_all},
    }
    return res


async def put_users_user_id(db: Session, raw_data: schemas.PutUsersUserId):
    user_id: int = raw_data.user_id
    username: str = raw_data.username
    password: str = raw_data.password
    role: str = raw_data.role
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "role": role,
            "user_id": user_id,
            "password": password,
            "username": username,
            "created_at": created_at,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_parking_lots_lot_id(db: Session, lot_id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.lot_id == lot_id))

    parking_lots_one = query.first()

    parking_lots_one = (
        (
            parking_lots_one.to_dict()
            if hasattr(parking_lots_one, "to_dict")
            else vars(parking_lots_one)
        )
        if parking_lots_one
        else parking_lots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_one": parking_lots_one},
    }
    return res


async def get_parking_records_record_id(db: Session, record_id: int):

    query = db.query(models.ParkingRecords)
    query = query.filter(and_(models.ParkingRecords.record_id == record_id))

    parking_records_one = query.first()

    parking_records_one = (
        (
            parking_records_one.to_dict()
            if hasattr(parking_records_one, "to_dict")
            else vars(parking_records_one)
        )
        if parking_records_one
        else parking_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_one": parking_records_one},
    }
    return res
