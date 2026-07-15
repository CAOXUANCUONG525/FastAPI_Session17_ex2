from pydantic import BaseModel
from datetime import date

class CreateDoctor(BaseModel):
    id: int
    name: str
    specialty: str

class CreatePatient(BaseModel):
    id: int
    patient_code: str
    doctor_id: int

class CreateInsurance(BaseModel):
    id: int
    insurance_number: str
    expiry_date: date  
    patient_id: int

class CreateMedication(BaseModel):
    id: int
    name: str

class Prescription(BaseModel):
    patient_id: int
    medication_id: int