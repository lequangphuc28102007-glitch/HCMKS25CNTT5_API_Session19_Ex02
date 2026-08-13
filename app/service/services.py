from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models import Clinic, Doctor, License
from app.schemas import ClinicCreate, DoctorUpdate

def create_clinic(db: Session, clinic_data: ClinicCreate) -> Clinic:
    db_clinic = Clinic(**clinic_data.model_dump())
    try:
        db.add(db_clinic)
        db.commit()
        db.refresh(db_clinic)
        return db_clinic
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi tạo phòng khám: {str(e)}"
        )

def get_clinic_by_id(db: Session, clinic_id: int) -> Clinic:
    clinic = db.query(Clinic).filter(Clinic.id == clinic_id).first()
    if not clinic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy phòng khám với ID: {clinic_id}"
        )
    return clinic

def update_doctor(db: Session, doctor_id: int, doctor_data: DoctorUpdate) -> Doctor:
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy bác sĩ với ID: {doctor_id}"
        )

    update_data = doctor_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(doctor, key, value)

    try:
        db.commit()
        db.refresh(doctor)
        return doctor
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi cập nhật thông tin bác sĩ: {str(e)}"
        )

def delete_license(db: Session, license_id: int) -> dict:
    license_obj = db.query(License).filter(License.id == license_id).first()
    if not license_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy chứng chỉ hành nghề với ID: {license_id}"
        )

    try:
        db.delete(license_obj)
        db.commit()
        return {"message": f"Xóa thành công chứng chỉ hành nghề ID {license_id}"}
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi xóa chứng chỉ: {str(e)}"
        )