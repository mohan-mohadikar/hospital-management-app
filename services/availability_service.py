from repositories.availability_repository import AvailabilityRepository
from models.user import UserRole


class AvailabilityService:

    def create_availability(self, doctor, start_time, end_time):
        if doctor.role != UserRole.doctor:
            raise PermissionError("Only doctors can add availability")
        return AvailabilityRepository.create_availability(doctor.id, start_time, end_time)

    def list_for_doctor(self, doctor_id):
        return AvailabilityRepository.list_availabilities_for_doctor(doctor_id)


availability_service = AvailabilityService()
