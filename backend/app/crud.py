from sqlalchemy.orm import Session

from .models import PatientDetails, PatientHealthReport
from .ai_service import generate_health_feedback
from .auth import hash_password, verify_password
from .prediction import predict_risk


def create_patient(db: Session, patient):
    db_patient = PatientDetails(
        name=patient.name,
        age=patient.age,
        gender=patient.gender,
        email=patient.email,
        dob=patient.dob,
        password_hash=hash_password(patient.password),
    )

    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)

    return db_patient


def login_patient(db: Session, email: str, password: str):
    patient = db.query(PatientDetails).filter(PatientDetails.email == email).first()

    if not patient:
        return None

    if not verify_password(password, patient.password_hash):
        return None

    return patient



def create_report(
    db: Session,
    patient_id: int,
    report
):
    prediction = predict_risk(
        report.glucose,
        report.haemoglobin,
        report.cholesterol,
        report.bmi
    )

    patient = db.query(PatientDetails).filter(PatientDetails.id == patient_id).first()

    remarks = generate_health_feedback(report,patient, prediction)

    db_report = PatientHealthReport(
        patient_id=patient_id,
        glucose=report.glucose,
        haemoglobin=report.haemoglobin,
        cholesterol=report.cholesterol,
        bmi=report.bmi,
        prediction=prediction,
        remarks=remarks
    )

    db.add(db_report)
    db.commit()
    db.refresh(db_report)

    return db_report


def get_reports(
    db: Session,
    patient_id: int
):
    return (
        db.query(PatientHealthReport)
        .filter(
            PatientHealthReport.patient_id
            == patient_id
        )
        .all()
    )

def get_report(
    db: Session,
    report_id: int
):
    return (
        db.query(PatientHealthReport)
        .filter(
            PatientHealthReport.id
            == report_id
        )
        .first()
    )

def update_report(
    db: Session,
    report_id: int,
    report_data
):
    report = get_report(
        db,
        report_id
    )

    if not report:
        return None

    update_data = report_data.model_dump(
        exclude_unset=True
    )

    for field, value in update_data.items():
        setattr(
            report,
            field,
            value
        )

    report.prediction = predict_risk(
        report.glucose,
        report.haemoglobin,
        report.cholesterol,
        report.bmi
    )

    report.remarks = (
        f"Patient falls under "
        f"{report.prediction}"
    )

    db.commit()
    db.refresh(report)

    return report

def delete_report(
    db: Session,
    report_id: int
):
    report = get_report(
        db,
        report_id
    )

    if not report:
        return None

    db.delete(report)
    db.commit()

    return report






# ---------------------------------------------------------------------------------------------------------------------


# def create_patient(db: Session, patient):
#     prediction = predict_health_risk(
#         patient.age, patient.glucose, patient.cholesterol, patient.bmi
#     )

#     feedback = generate_health_feedback(patient, prediction)

#     db_patient = PatientDetails(
#         **patient.model_dump(), prediction=prediction, feedback=feedback
#     )

#     db.add(db_patient)
#     db.commit()
#     db.refresh(db_patient)
#     print(db_patient)
#     return db_patient


# def get_patients(db: Session):
#     return db.query(PatientDetails).all()


# def get_patient(db: Session, patient_id: int):
#     return db.query(PatientDetails).filter(PatientDetails.id == patient_id).first()


# def update_patient(db: Session, patient_id: int, patient_data):
#     patient = get_patient(db, patient_id)

#     if not patient:
#         return None

#     # prediction = predict_health_risk(
#     #     patient_data.age,
#     #     patient_data.blood_pressure,
#     #     patient_data.cholesterol,
#     #     patient_data.bmi
#     # )

#     for key, value in patient_data.model_dump(exclude_unset=True).items():
#         setattr(patient, key, value)

#     # patient.prediction = prediction

#     db.commit()
#     db.refresh(patient)

#     return patient


# def delete_patient(db: Session, patient_id: int):
#     patient = get_patient(db, patient_id)

#     if not patient:
#         return None

#     db.delete(patient)
#     db.commit()

#     return patient
