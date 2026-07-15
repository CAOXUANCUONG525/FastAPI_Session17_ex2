from sqlalchemy import Column, String, Integer, Float, ForeignKey, Table, Date
from sqlalchemy.orm import relationship
from database import Base

patient_medication = Table(
    "patient_medication",
    Base.metadata,
    Column("patient_id", Integer, ForeignKey("patients.id"), primary_key= True),
    Column("medication_id", Integer, ForeignKey("medications.id"), primary_key= True)
)
class DoctorModel(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    specialty = Column(String(100))

    patients = relationship("PatientModel", back_populates="doctor")

class PatientModel(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key= True)
    patient_code = Column(String(100), unique=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"))

    doctor = relationship("DoctorModel", back_populates="patients")
    insurance = relationship("InsuranceModel", back_populates="patient", uselist= False)
    medications = relationship("MedicationModel",secondary = patient_medication ,back_populates="patients")

class InsuranceModel(Base):
    __tablename__ = "insurances"

    id = Column(Integer, primary_key=True)
    insurance_number = Column(String(100), unique=True)
    expiry_date = Column(Date)
    patient_id = Column(Integer, ForeignKey("patients.id"), unique=True)

    patient = relationship("PatientModel", back_populates="insurance")

class MedicationModel(Base):
    __tablename__ = "medications"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))

    patients = relationship("PatientModel",secondary=patient_medication ,back_populates="medications")