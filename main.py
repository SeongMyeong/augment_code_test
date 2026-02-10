from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas, crud
from database import engine, get_db

# Create tables if they don't exist (though we expect them to exist)
# models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Management API",
    description="API for managing student attendance, seats, and parent monitoring.",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Student Management API"}

# --- Attendance ---
@app.post("/attendance/check-in", response_model=schemas.AttendanceResponse, tags=["Attendance"])
def check_in(attendance: schemas.AttendanceCreate, db: Session = Depends(get_db)):
    """
    Student Check-in. 
    Recorded with current server timestamp.
    """
    return crud.create_attendance(db=db, attendance=attendance)

# --- Seats ---
@app.post("/seats/{seat_number}/occupy", response_model=schemas.SeatResponse, tags=["Seats"])
def occupy_seat(seat_number: int, student_id: int, db: Session = Depends(get_db)):
    """
    Occupy a seat. Fails if seat is taken or student has another seat.
    """
    # Note: Using query param or body for student_id? 
    # RESTful convention: usually body, but for simple action query is ok.
    # Let's use Query param implicit in FastAPI default for scalar types not in path
    return crud.occupy_seat(db=db, seat_number=seat_number, student_id=student_id)

@app.post("/seats/{seat_number}/release", response_model=schemas.SeatResponse, tags=["Seats"])
def release_seat(seat_number: int, db: Session = Depends(get_db)):
    """
    Release a seat.
    """
    return crud.release_seat(db=db, seat_number=seat_number)

# --- Parents ---
@app.get("/parents/{parent_id}/attendance", response_model=List[schemas.StudentAttendanceResponse], tags=["Parents"])
def get_child_attendance(parent_id: int, db: Session = Depends(get_db)):
    """
    Get attendance status of all children for a given parent.
    """
    return crud.get_children_attendance(db=db, parent_id=parent_id)

# --- New Features (Refactoring) ---
@app.patch("/attendance/{attendance_id}/note", response_model=schemas.AttendanceResponse, tags=["Attendance"])
def update_attendance_note(attendance_id: int, note_update: schemas.AttendanceNoteUpdate, db: Session = Depends(get_db)):
    """
    Update the note/remarks for a specific attendance record.
    """
    return crud.update_attendance_note(db=db, attendance_id=attendance_id, note=note_update.note)

@app.put("/users/{user_id}/contact", response_model=schemas.UserContactResponse, tags=["Users"])
def update_user_contact(user_id: int, contact_update: schemas.UserContactUpdate, db: Session = Depends(get_db)):
    """
    Update user's emergency contact phone number.
    """
    return crud.update_user_contact(db=db, user_id=user_id, phone_number=contact_update.phone_number)

@app.get("/users/{user_id}/contact", response_model=schemas.UserContactResponse, tags=["Users"])
def get_user_contact(user_id: int, db: Session = Depends(get_db)):
    """
    Get user's contact info.
    """
    user = crud.get_user(db, user_id)
    if not user:
         raise HTTPException(status_code=404, detail="User not found")
    return user

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
