from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Enum, Text, BigInteger
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base
import enum

class UserRole(str, enum.Enum):
    STUDENT = "STUDENT"
    PARENT = "PARENT"
    ADMIN = "ADMIN"
    TEACHER = "TEACHER" # Assuming potential role

    # Fallback to handle existing enum values if they differ, 
    # but for now we define standard ones.

class User(Base):
    __tablename__ = "users"

    id = Column(BigInteger, primary_key=True, index=True)
    username = Column(String(255), nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), nullable=False)
    class_name = Column(String(50), nullable=True)
    device_token = Column(String(255), nullable=True)
    phone_number = Column(String(20), nullable=True)

    # Relationships
    attendances = relationship("Attendance", back_populates="student")
    seat = relationship("Seat", back_populates="student", uselist=False)
    sent_messages = relationship("Message", foreign_keys="Message.sender_id", back_populates="sender")
    received_messages = relationship("Message", foreign_keys="Message.receiver_id", back_populates="receiver")

    # Many-to-Many relationships via association tables (mapped as 1-to-many here for explicit control or many-to-many)
    # For simplicity based on table map:
    parent_map = relationship("StudentParentMap", foreign_keys="StudentParentMap.student_id", back_populates="student")
    
class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(BigInteger, primary_key=True, index=True)
    student_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    timestamp = Column(DateTime, nullable=False, default=func.now())
    status = Column(String(50), nullable=False) # Enum in DB, treating as String for flexibility in code or define another Enum
    note = Column(String(255), nullable=True)

    student = relationship("User", back_populates="attendances")

class Seat(Base):
    __tablename__ = "seats"

    id = Column(BigInteger, primary_key=True, index=True)
    seat_number = Column(Integer, unique=True, nullable=False)
    is_occupied = Column(Boolean, default=False, nullable=False)
    student_id = Column(BigInteger, ForeignKey("users.id"), nullable=True, unique=True)

    student = relationship("User", back_populates="seat")

class Message(Base):
    __tablename__ = "messages"

    id = Column(BigInteger, primary_key=True, index=True)
    sender_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    receiver_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    content = Column(Text, nullable=False)
    is_read = Column(Boolean, default=False, nullable=False)
    timestamp = Column(DateTime, default=func.now(), nullable=False)

    sender = relationship("User", foreign_keys=[sender_id], back_populates="sent_messages")
    receiver = relationship("User", foreign_keys=[receiver_id], back_populates="received_messages")

class StudentParentMap(Base):
    __tablename__ = "student_parent_map"

    id = Column(BigInteger, primary_key=True, index=True)
    student_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    parent_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)

    student = relationship("User", foreign_keys=[student_id], back_populates="parent_map")
    # parent = relationship("User", foreign_keys=[parent_id]) # Add if needed
