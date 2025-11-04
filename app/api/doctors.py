from fastapi import APIRouter, HTTPException, status, Depends, Query
from typing import List, Annotated, Optional
from datetime import datetime, timedelta, date
from beanie import PydanticObjectId
from auth import get_current_user_from_token
from auth import require_admin, get_current_user_from_token


from models.documents import (
    Doctor,
    DoctorCreate,
    DoctorResponse,
    Appointment,
    AppointmentIn,
    User,
    VALID_START_TIME,
    VALID_END_TIME
)
from datetime import datetime, timedelta, time


router = APIRouter(prefix="/doctors", tags=["doctors"])

def generate_time_slots(slots_per_day: int):
    """Generate evenly spaced time slots between VALID_START_TIME and VALID_END_TIME."""
    start = datetime.combine(datetime.today(), VALID_START_TIME)
    end = datetime.combine(datetime.today(), VALID_END_TIME)
    total_minutes = (end - start).seconds // 60
    interval = total_minutes // slots_per_day  # equal division

    slots = [(start + timedelta(minutes=i * interval)).strftime("%H:%M") for i in range(slots_per_day)]
    return slots

# --- Utility function for serialization ---
def serialize_doc(doc):
    if not doc:
        return None
    data = doc.model_dump(by_alias=True)
    if "_id" in data:
        data["_id"] = str(data["_id"])
    if "id" in data:
        data["id"] = str(data["id"])
    return data


# ✅ Get available doctors for a specific day
@router.get("/available", response_model=List[DoctorResponse])
async def get_available_doctors(
    day: Optional[str] = Query(None, description="Day name or 'Today'/'Tomorrow'")
):
    today = date.today()
    if day:
        if day.lower() == "today":
            day_name = today.strftime("%A")
            query_date = today
        elif day.lower() == "tomorrow":
            query_date = today + timedelta(days=1)
            day_name = query_date.strftime("%A")
        else:
            day_name = day.capitalize()
            days_map = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            if day_name not in days_map:
                raise HTTPException(status_code=400, detail=f"Invalid day: {day}")
            current_idx = today.weekday()
            target_idx = days_map.index(day_name)
            delta_days = (target_idx - current_idx) % 7
            query_date = today + timedelta(days=delta_days)
    else:
        day_name = today.strftime("%A")
        query_date = today

    doctors = await Doctor.find_all().to_list()

    available_list = []
    for doc in doctors:
        if day_name not in doc.available_days:
            continue

        # Count already booked (non-canceled) appointments
        booked_appointments = await Appointment.find({
            "doctor_id": str(doc.id),
            "appointment_date": query_date.strftime("%Y-%m-%d"),
            "is_canceled": False
        }).to_list()

        booked_times = [a.time_slot for a in booked_appointments]
        all_slots = generate_time_slots(doc.slots_per_day)

        # Filter available time slots
        available_times = [slot for slot in all_slots if slot not in booked_times]

        doc_dict = serialize_doc(doc)
        doc_dict["available_slots"] = len(available_times)
        doc_dict["available_timings"] = available_times  # 👈 Add this list for frontend display

        available_list.append(doc_dict)

    return available_list

# ✅ Get my appointments (for logged-in user)
@router.get("/appointments/my")
async def get_my_appointments(
    current_user: Annotated[User, Depends(get_current_user_from_token)]
):
    if not current_user:
        raise HTTPException(status_code=401, detail="Unauthorized")

    # Get all appointments for this user
    appointments = await Appointment.find(
        {"user_id": str(current_user.id)}
    ).to_list()

    serialized = []
    for appt in appointments:
        appt_data = appt.model_dump(by_alias=True)
        appt_data["_id"] = str(appt.id)
        appt_data["doctor_id"] = str(appt.doctor_id)

        # 🔍 Fetch doctor info for each appointment
        try:
            doctor = await Doctor.get(PydanticObjectId(appt.doctor_id))
        except Exception:
            doctor = None

        # 🩺 Include doctor name and specialty if available
        if doctor:
            appt_data["doctor_name"] = doctor.name
            appt_data["specialty"] = doctor.specialty
        else:
            appt_data["doctor_name"] = "Unknown Doctor"
            appt_data["specialty"] = ""

        serialized.append(appt_data)

    return serialized

# ✅ Add a new doctor (Admin only)
@router.post("/", response_model=DoctorResponse, status_code=status.HTTP_201_CREATED)
async def add_doctor(
    doctor_data: DoctorCreate,
    admin_user: Annotated[User, Depends(require_admin)]
):
    existing = await Doctor.find_one({
        "name": doctor_data.name,
        "specialty": doctor_data.specialty
    })
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Doctor with same name and specialty already exists."
        )

    valid_days = {"Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"}
    if not doctor_data.available_days:
        raise HTTPException(status_code=400, detail="Available days cannot be empty.")

    normalized_days = []
    for day in doctor_data.available_days:
        if day.capitalize() not in valid_days:
            raise HTTPException(status_code=400, detail=f"Invalid day: {day}")
        normalized_days.append(day.capitalize())

    doctor = Doctor(
        name=doctor_data.name.strip(),
        specialty=doctor_data.specialty.strip(),
        slots_per_day=doctor_data.slots_per_day,
        available_slots=doctor_data.slots_per_day,
        available_days=normalized_days
    )
    await doctor.insert()
    return serialize_doc(doctor)


# ✅ Fetch all doctors
@router.get("/", response_model=List[DoctorResponse])
async def list_doctors():
    doctors = await Doctor.find_all().to_list()
    return [serialize_doc(doc) for doc in doctors]


# ✅ Fetch doctor details by ID
@router.get("/{doctor_id}", response_model=DoctorResponse)
async def get_doctor_details(doctor_id: str):
    try:
        doctor = await Doctor.get(PydanticObjectId(doctor_id))
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid doctor ID format")

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return serialize_doc(doctor)


# ✅ Book appointment
@router.post("/{doctor_id}/appointments/", status_code=status.HTTP_201_CREATED)
async def book_appointment(
    doctor_id: str,
    appointment: AppointmentIn,
    current_user: Annotated[User, Depends(get_current_user_from_token)]
):
    try:
        doctor = await Doctor.get(PydanticObjectId(doctor_id))
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid doctor ID format")

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    try:
        app_date = datetime.strptime(appointment.appointment_date, "%Y-%m-%d").date()
        app_time = datetime.strptime(appointment.time_slot, "%H:%M").time()
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date/time format. Use YYYY-MM-DD and HH:MM")

    if not (VALID_START_TIME <= app_time <= VALID_END_TIME):
        raise HTTPException(
            status_code=400,
            detail=f"Time must be between {VALID_START_TIME.strftime('%H:%M')} and {VALID_END_TIME.strftime('%H:%M')}"
        )

    day_name = app_date.strftime("%A")
    if day_name not in doctor.available_days:
        raise HTTPException(status_code=400, detail=f"Doctor not available on {day_name}")

    appointment_datetime = datetime.combine(app_date, app_time)

    # Check if this slot is already booked
    existing = await Appointment.find_one({
        "doctor_id": doctor_id,
        "appointment_datetime": appointment_datetime,
        "is_canceled": False
    })
    if existing:
        raise HTTPException(status_code=409, detail="This slot is already booked.")

    # Count how many appointments already exist for that date
    booked_count = await Appointment.find({
        "doctor_id": doctor_id,
        "appointment_date": app_date.strftime("%Y-%m-%d"),
        "is_canceled": False
    }).count()

    if booked_count >= doctor.slots_per_day:
        raise HTTPException(status_code=409, detail="Doctor is fully booked for that day.")

    new_appointment = Appointment(
        doctor_id=doctor_id,
        user_id=str(current_user.id),
        patient_name=appointment.patient_name,
        appointment_date=appointment.appointment_date,
        time_slot=appointment.time_slot,
        appointment_datetime=appointment_datetime,
        is_canceled=False
    )
    await new_appointment.insert()
    return serialize_doc(new_appointment)


# ✅ Cancel appointment
@router.delete("/appointments/{appointment_id}", response_model=dict, status_code=status.HTTP_200_OK)
async def cancel_appointment(
    appointment_id: str,
    current_user: Annotated[User, Depends(get_current_user_from_token)]
):
    try:
        appointment = await Appointment.get(PydanticObjectId(appointment_id))
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid appointment ID format")

    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    if str(current_user.id) != getattr(appointment, "user_id", None) and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to cancel this appointment")

    if appointment.is_canceled:
        raise HTTPException(status_code=400, detail="Appointment already canceled")

    # Mark canceled
    await Appointment.find_one(Appointment.id == appointment.id).update({"$set": {"is_canceled": True}})

    return {"message": "Appointment canceled successfully"}

from fastapi import HTTPException

@router.get("/{doctor_id}/booked_slots")
async def get_booked_slots(doctor_id: str, date: str):
    """
    Returns a list of booked (non-canceled) time slots for a given doctor and date.
    """
    try:
        doctor = await Doctor.get(PydanticObjectId(doctor_id))
        if not doctor:
            raise HTTPException(status_code=404, detail="Doctor not found")
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid doctor ID")

    # ✅ Only non-canceled appointments
    appointments = await Appointment.find({
        "doctor_id": doctor_id,
        "appointment_date": date,
        "is_canceled": False
    }).to_list()

    # Normalize time format to HH:MM
    booked_slots = [
        datetime.strptime(appt.time_slot, "%H:%M").strftime("%H:%M")
        for appt in appointments
    ]

    return {"booked_slots": booked_slots}
