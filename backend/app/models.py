from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Date,
    ForeignKey,
    Text
)

from sqlalchemy.orm import relationship

from .database import Base


class PatientDetails(Base):
    __tablename__ = "patient_details"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100))
    age = Column(Integer)
    gender = Column(String(20))
    email = Column(String(100), unique=True)
    dob = Column(Date)

    password_hash = Column(String)

    reports = relationship(
        "PatientHealthReport",
        back_populates="patient",
        cascade="all, delete-orphan"
    )


class PatientHealthReport(Base):
    __tablename__ = "patient_health_report"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patient_details.id")
    )

    glucose = Column(Float)
    haemoglobin = Column(Float)
    cholesterol = Column(Float)
    bmi = Column(Float)

    prediction = Column(String(50))
    remarks = Column(Text)

    patient = relationship(
        "PatientDetails",
        back_populates="reports"
    )