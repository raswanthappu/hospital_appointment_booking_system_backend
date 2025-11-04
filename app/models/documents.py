import os
from datetime import datetime, time
from typing import Optional, ClassVar, List
from beanie import Document, PydanticObjectId
from pydantic import BaseModel, Field, conint
from pymongo import IndexModel, ASCENDING
from bson import ObjectId
from fastapi import FastAPI

# --- User/Auth Schemas ---

class LoginRequest(BaseModel):
    username: str
    password: str


class UserCreate(BaseModel):
    username: str = Field(..., min_length=2)
    password: str = Field(..., min_length=6)
    role: str = Field(..., pattern="^(admin|user)$", description="Role must be 'admin' or 'user'")


# --- Custom JSON Encoders ---

CUSTOM_JSON_ENCODERS = {
    ObjectId: str,
    PydanticObjectId: str,
    datetime: lambda dt: dt.isoformat(),
}


# --- Pydantic Schemas for Request/Response ---

class DoctorBase(BaseModel):
    name: str = Field(..., min_length=2, description="Doctor's full name.")
    specialty: str = Field(..., min_length=2, description="Doctor's medical specialty.")
    slots_per_day: conint(gt=0) = Field(..., description="Total number of bookable slots per day.")
    available_days: List[str] = Field(
        ..., 
        description="List of days the doctor is available (e.g. ['Monday', 'Wednesday'])"
    )

class DoctorCreate(DoctorBase):
    pass

class DoctorOut(BaseModel):
    id: str = Field(..., alias="_id")
    name: str
    specialty: str
    available_slots: conint(ge=0)
    slots_per_day: conint(gt=0)
    available_days: List[str] = Field(
        ..., alias="availableDays",description="List of weekdays when the doctor is available, e.g. ['Monday', 'Wednesday']"
    )

    class Config:
        populate_by_name = True
        json_encoders = {
            PydanticObjectId: str
        }

class AppointmentIn(BaseModel):
    """
    Input schema for booking a new appointment.
    This model is used by API routes when a user books an appointment.
    """
    patient_name: str = Field(..., min_length=2, description="Full name of the patient.")
    appointment_date: str = Field(
        ...,
        description="Date in YYYY-MM-DD format (e.g., 2025-12-01)"
    )
    time_slot: str = Field(
        ...,
        description="Time in HH:MM format (e.g., 09:00)"
    )

    def to_datetime(self) -> datetime:
        """Converts appointment_date and time_slot → datetime."""
        try:
            date_part = datetime.strptime(self.appointment_date, "%Y-%m-%d").date()
            time_part = datetime.strptime(self.time_slot, "%H:%M").time()
            return datetime.combine(date_part, time_part)
        except ValueError:
            raise ValueError("Invalid date or time format. Use YYYY-MM-DD and HH:MM.")


class DoctorResponse(DoctorBase):
    id: str = Field(..., alias="_id")
    available_slots: conint(ge=0)

    class Config:
        populate_by_name = True
        json_encoders = {
            ObjectId: str
        }


class AppointmentCreate(BaseModel):
    patient_name: str = Field(..., min_length=2)
    appointment_date: str = Field(..., description="Date in YYYY-MM-DD format (e.g., 2025-12-01)")
    time_slot: str = Field(..., description="Time in HH:MM format (e.g., 09:00)")


class AppointmentResponse(BaseModel):
    id: str = Field(..., alias="_id")
    doctor_id: str
    patient_name: str
    appointment_datetime: datetime
    is_canceled: bool

    class Config:
        populate_by_name = True
        json_encoders = CUSTOM_JSON_ENCODERS


# --- Beanie Document Models ---

class Doctor(Document, DoctorBase):
    available_slots: conint(ge=0) = Field(..., description="Current number of available slots.")

    class Settings:
        name = "doctors"
        indexes = [
            IndexModel([("name", ASCENDING), ("specialty", ASCENDING)], unique=True)
        ]


class Appointment(Document, AppointmentCreate):
    doctor_id: str
    user_id: str 
    appointment_datetime: datetime
    is_canceled: bool = False

    class Settings:
        name = "appointments"
        indexes: ClassVar[list] = [
            IndexModel(
                [("doctor_id", ASCENDING), ("appointment_datetime", ASCENDING)],
                unique=True,
                partialFilterExpression={"is_canceled": False},
            )
        ]


class User(Document):
    username: str = Field(..., unique=True)
    hashed_password: str
    role: str = Field(..., pattern="^(admin|user)$")

    class Settings:
        name = "users"
        indexes = [IndexModel([("username", ASCENDING)], unique=True)]


# --- Utility: Convert ObjectId → str in responses ---

def serialize_doc(doc):
    if isinstance(doc, list):
        return [serialize_doc(d) for d in doc]
    if isinstance(doc, Document):
        doc = doc.dict()
    if isinstance(doc, dict):
        return {k: str(v) if isinstance(v, (ObjectId, PydanticObjectId)) else v for k, v in doc.items()}
    return doc

VALID_START_TIME = time(9, 0)
VALID_END_TIME = time(17, 0)
