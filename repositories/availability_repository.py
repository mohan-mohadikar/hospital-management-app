from extensions import db
from models.availability import Availability


class AvailabilityRepository:

    @staticmethod
    def create_availability(doctor_id, start_time, end_time):
        slot = Availability(doctor_id=doctor_id, start_time=start_time, end_time=end_time)
        db.session.add(slot)
        db.session.commit()
        return slot

    @staticmethod
    def get_availability_by_id(avail_id):
        return Availability.query.get(avail_id)

    @staticmethod
    def list_availabilities_for_doctor(doctor_id):
        return Availability.query.filter_by(doctor_id=doctor_id).all()
