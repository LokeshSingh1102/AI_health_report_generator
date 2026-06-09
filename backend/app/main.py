from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from . import crud, schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Health Prediction API",
    version="1.0.0"
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def health_api():
    return {"message":"heartbeat check"}


@app.post("/signup")
def signup(
    patient: schemas.PatientSignup,
    db: Session = Depends(get_db)
):
    return crud.create_patient(
        db,
        patient
    )

@app.post("/login")
def login(
    credentials: schemas.PatientLogin,
    db: Session = Depends(get_db)
):
    patient = crud.login_patient(
        db,
        credentials.email,
        credentials.password
    )

    if not patient:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    return {
        "message": "Login successful",
        "patient_id": patient.id
    }

# Reports 

@app.post(
    "/patients/{patient_id}/reports"
)
def create_report(
    patient_id: int,
    report: schemas.ReportCreate,
    db: Session = Depends(get_db)
):
    return crud.create_report(
        db,
        patient_id,
        report
    )

@app.get(
    "/patients/{patient_id}/reports"
)
def get_reports(
    patient_id: int,
    db: Session = Depends(get_db)
):
    return crud.get_reports(
        db,
        patient_id
    )


@app.get(
    "/reports/{report_id}"
)
def get_report(
    report_id: int,
    db: Session = Depends(get_db)
):
    return crud.get_report(
        db,
        report_id
    )


@app.patch(
    "/reports/{report_id}"
)
def update_report(
    report_id: int,
    report: schemas.ReportUpdate,
    db: Session = Depends(get_db)
):
    return crud.update_report(
        db,
        report_id,
        report
    )

@app.delete(
    "/reports/{report_id}"
)
def delete_report(
    report_id: int,
    db: Session = Depends(get_db)
):
    return crud.delete_report(
        db,
        report_id
    )



#--------------------------------------------------------------------------------------------------------------------

# @app.post("/patients", response_model=schemas.PatientResponse)
# def create_patient(
#     patient: schemas.PatientCreate,
#     db: Session = Depends(get_db)
# ):
#     return crud.create_patient(db, patient)


# @app.get("/patients",
#          response_model=list[schemas.PatientResponse])
# def get_patients(
#     db: Session = Depends(get_db)
# ):
#     return crud.get_patients(db)


# @app.get("/patients/{patient_id}",
#           response_model=schemas.PatientResponse)
# def get_patient(
#     patient_id: int,
#     db: Session = Depends(get_db)
# ):
#     patient = crud.get_patient(db, patient_id)

#     if not patient:
#         raise HTTPException(
#             status_code=404,
#             detail="Patient not found"
#         )

#     return patient


# @app.put("/patients/{patient_id}",
#          response_model=schemas.PatientResponse)
# def update_patient(
#     patient_id: int,
#     patient: schemas.PatientUpdate,
#     db: Session = Depends(get_db)
# ):
#     updated = crud.update_patient(
#         db,
#         patient_id,
#         patient
#     )

#     if not updated:
#         raise HTTPException(
#             status_code=404,
#             detail="Patient not found"
#         )

#     return updated


# @app.delete("/patients/{patient_id}")
# def delete_patient(
#     patient_id: int,
#     db: Session = Depends(get_db)
# ):
#     deleted = crud.delete_patient(
#         db,
#         patient_id
#     )

#     if not deleted:
#         raise HTTPException(
#             status_code=404,
#             detail="Patient not found"
#         )

#     return {
#         "message": "Patient deleted successfully"
#     }