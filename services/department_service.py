from repositories.department_repository import DepartmentRepository
from repositories.user_repository import UserRepository
from models.user import UserRole
from extensions import db


class DepartmentService:
    """Business logic for departments and doctor onboarding."""

    def create_department(self, name: str):
        return DepartmentRepository.create_department(name)

    def list_departments(self):
        return DepartmentRepository.list_departments()

    def onboard_doctor(self, email: str, password: str):
        """Create a doctor user."""
        return UserRepository.create_user(email, password, UserRole.doctor.value)

    def assign_doctor(self, doctor_id: int, dept_id: int):
        doctor = UserRepository.find_by_id(doctor_id)
        if not doctor:
            raise ValueError("Doctor not found")
        if doctor.role != UserRole.doctor:
            raise ValueError("User is not a doctor")

        dept = DepartmentRepository.find_by_id(dept_id)
        if not dept:
            raise ValueError("Department not found")

        doctor.department_id = dept.id
        db.session.commit()
        return doctor


department_service = DepartmentService()
