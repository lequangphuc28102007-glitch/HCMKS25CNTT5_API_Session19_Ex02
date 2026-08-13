from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app.schemas import ClinicCreate, ClinicDetailResponse, DoctorUpdate, DoctorResponse
from app import service

# Khởi tạo bảng trong cơ sở dữ liệu nếu chưa tồn tại
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Hệ thống Quản lý Y tế API",
    description="API Quản lý Phòng khám, Bác sĩ và Chứng chỉ hành nghề",
    version="1.0.0"
)

# 1. API Tạo mới Phòng khám
@app.post(
    "/clinics",
    response_model=ClinicDetailResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Tạo mới phòng khám"
)
def create_clinic_endpoint(clinic_in: ClinicCreate, db: Session = Depends(get_db)):
    return service.create_clinic(db=db, clinic_data=clinic_in)


@app.get(
    "/clinics/{clinic_id}",
    response_model=ClinicDetailResponse,
    status_code=status.HTTP_200_OK,
    summary="Lấy chi tiết thông tin phòng khám"
)
def read_clinic_endpoint(clinic_id: int, db: Session = Depends(get_db)):
    return service.get_clinic_by_id(db=db, clinic_id=clinic_id)


@app.patch(
    "/doctors/{doctor_id}",
    response_model=DoctorResponse,
    status_code=status.HTTP_200_OK,
    summary="Cập nhật động thông tin bác sĩ"
)
def update_doctor_endpoint(
    doctor_id: int,
    doctor_in: DoctorUpdate,
    db: Session = Depends(get_db)
):
    return service.update_doctor(db=db, doctor_id=doctor_id, doctor_data=doctor_in)


@app.delete(
    "/licenses/{license_id}",
    status_code=status.HTTP_200_OK,
    summary="Xóa vĩnh viễn chứng chỉ hành nghề"
)
def delete_license_endpoint(license_id: int, db: Session = Depends(get_db)):
    return service.delete_license(db=db, license_id=license_id)