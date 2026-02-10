from sqlalchemy.orm import Session
from sqlalchemy import desc
from fastapi import HTTPException
import models, schemas
from datetime import datetime

# --- Attendance ---
def create_attendance(db: Session, attendance: schemas.AttendanceCreate):
    # Verify student exists
    student = db.query(models.User).filter(models.User.id == attendance.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    db_attendance = models.Attendance(
        student_id=attendance.student_id,
        status=attendance.status,
        timestamp=datetime.now()
    )
    db.add(db_attendance)
    db.commit()
    db.refresh(db_attendance)
    return db_attendance

# --- Seats ---
def get_seat(db: Session, seat_number: int):
    return db.query(models.Seat).filter(models.Seat.seat_number == seat_number).first()

def occupy_seat(db: Session, seat_number: int, student_id: int):
    seat = get_seat(db, seat_number)
    if not seat:
        # Auto-create seat if it doesn't exist? For now, assume seats might need to pre-exist or we create them.
        # Let's create if not exists for convenience
        seat = models.Seat(seat_number=seat_number)
        db.add(seat)
        # Don't commit yet
    
    if seat.is_occupied:
        if seat.student_id == student_id:
            return seat # Already occupied by same student
        raise HTTPException(status_code=400, detail="Seat is already occupied")

    # Check if student already has a seat?
    existing_seat = db.query(models.Seat).filter(models.Seat.student_id == student_id).first()
    if existing_seat and existing_seat.seat_number != seat_number:
         raise HTTPException(status_code=400, detail=f"Student already has seat {existing_seat.seat_number}")

    seat.is_occupied = True
    seat.student_id = student_id
    db.add(seat)
    db.commit()
    db.refresh(seat)
    return seat

def release_seat(db: Session, seat_number: int):
    seat = get_seat(db, seat_number)
    if not seat:
        raise HTTPException(status_code=404, detail="Seat not found")
    
    seat.is_occupied = False
    seat.student_id = None
    db.add(seat)
    db.commit()
    db.refresh(seat)
    return seat

# --- Parent ---
def get_children_attendance(db: Session, parent_id: int):
    # Get all maps for this parent
    links = db.query(models.StudentParentMap).filter(models.StudentParentMap.parent_id == parent_id).all()
    if not links:
        raise HTTPException(status_code=404, detail="No students found for this parent") # OR return empty list
    
    results = []
    for link in links:
        student = link.student
        latest_attendance = db.query(models.Attendance)\
            .filter(models.Attendance.student_id == student.id)\
            .order_by(desc(models.Attendance.timestamp))\
            .first()
        
        results.append({
            "student_name": student.username,
            "class_name": student.class_name,
            "last_attendance": latest_attendance.timestamp if latest_attendance else None,
            "status": latest_attendance.status if latest_attendance else "ABSENT"
        })
    return results

# --- Refactoring Features ---
def update_attendance_note(db: Session, attendance_id: int, note: str):
    attendance = db.query(models.Attendance).filter(models.Attendance.id == attendance_id).first()
    if not attendance:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    
    attendance.note = note
    db.commit()
    db.refresh(attendance)
    return attendance

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def update_user_contact(db: Session, user_id: int, phone_number: str):
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user.phone_number = phone_number
    db.commit()
    db.refresh(user)
    return user
