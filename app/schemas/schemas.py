from typing import List, Optional
from pydantic import BaseModel, ConfigDict

# --- Doctor Schemas ---
class DoctorBase(BaseModel):
    doctor_code: str
    salary: float

class DoctorCreate(DoctorBase):
    clinic_id: int

class DoctorUpdate(BaseModel):
    doctor_code: Optional[str] = None
    salary: Optional[float] = None
    clinic_id: Optional[int] = None

class DoctorResponse(DoctorBase):
    id: int
    clinic_id: int

    model_config = ConfigDict(from_attributes=True)


class ClinicCreate(BaseModel):
    clinic_name: str
    specialty: str

class ClinicDetailResponse(BaseModel):
    id: int
    clinic_name: str
    specialty: str
    doctors: List[DoctorResponse] = []

    model_config = ConfigDict(from_attributes=True)


class LicenseCreate(BaseModel):
    license_number: str
    issue_by: str
    doctor_id: int

class LicenseResponse(BaseModel):
    id: int
    license_number: str
    issue_by: str
    doctor_id: int

    model_config = ConfigDict(from_attributes=True)