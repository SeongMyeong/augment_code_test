from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# --- Attendance Schemas ---
class AttendanceCreate(BaseModel):
    student_id: int
    status: str = "PRESENT" # Default status
    note: Optional[str] = None

class AttendanceResponse(BaseModel):
    id: int
    student_id: int
    timestamp: datetime
    status: str
    note: Optional[str]

    class Config:
        from_attributes = True

class AttendanceNoteUpdate(BaseModel):
    note: str

# --- Seat Schemas ---
class SeatBase(BaseModel):
    seat_number: int

class SeatUpdate(BaseModel):
    student_id: Optional[int] = None # If None, release seat? Or separate endpoints?
    # Separate endpoints preferred for clarity, but this DTO can serve both.

class SeatResponse(BaseModel):
    id: int
    seat_number: int
    is_occupied: bool
    student_id: Optional[int]

    class Config:
        from_attributes = True

# --- Parent View Schemas ---
class StudentAttendanceResponse(BaseModel):
    student_name: str
    class_name: Optional[str]
    last_attendance: Optional[datetime]
    status: Optional[str]

    class Config:
        from_attributes = True

# --- Contact Schemas ---
class UserContactUpdate(BaseModel):
    phone_number: str

class UserContactResponse(BaseModel):
    id: int
    username: str
    phone_number: Optional[str]

    class Config:
        from_attributes = True
