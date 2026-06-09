from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional


class PatientSignup(BaseModel):
    name: str
    age: int
    gender: str
    email: EmailStr
    dob: date
    password: str


class PatientLogin(BaseModel):
    email: EmailStr
    password: str


class PatientResponse(BaseModel):
    id: int
    name: str
    age: int
    gender: str
    email: str
    dob: date

    class Config:
        from_attributes = True


class PatientUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    dob: Optional[date] = None


class ReportCreate(BaseModel):
    glucose: float
    haemoglobin: float
    cholesterol: float
    bmi: float


class ReportUpdate(BaseModel):
    glucose: Optional[float] = None
    haemoglobin: Optional[float] = None
    cholesterol: Optional[float] = None
    bmi: Optional[float] = None


class ReportResponse(BaseModel):
    id: int
    patient_id: int
    glucose: float
    haemoglobin: float
    cholesterol: float
    bmi: float
    prediction: str | None
    remarks: str | None

    class Config:
        from_attributes = True