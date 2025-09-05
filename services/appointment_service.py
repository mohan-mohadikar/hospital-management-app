from repositories.appointment_repository import AppointmentRepository
from repositories.availability_repository import AvailabilityRepository
from models.user import UserRole


class AppointmentService:

    def book_appointment(self, member, doctor_id, availability_id):
        if member.role != UserRole.member:
            raise PermissionError("Only members can book appointments")

        slot = AvailabilityRepository.get_availability_by_id(availability_id)
        if not slot:
            raise ValueError("Availability not found")

        # prevent double booking
        if AppointmentRepository.find_existing(availability_id):
            raise ValueError("This slot is already booked")

        return AppointmentRepository.create_appointment(member.id, doctor_id, availability_id)

    def list_for_member(self, member_id):
        return AppointmentRepository.list_for_member(member_id)

    def list_all(self, user):
        if user.role != UserRole.admin:
            raise PermissionError("Only admin can see all appointments")
        return AppointmentRepository.list_all()


appointment_service = AppointmentService()
