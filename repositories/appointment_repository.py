from extensions import db
from models.appointment import Appointment


class AppointmentRepository:

    @staticmethod
    def create_appointment(member_id, doctor_id, availability_id):
        appt = Appointment(member_id=member_id, doctor_id=doctor_id, availability_id=availability_id)
        db.session.add(appt)
        db.session.commit()
        return appt

    @staticmethod
    def find_existing(availability_id):
        """Check if an appointment already exists for this slot."""
        return Appointment.query.filter_by(availability_id=availability_id).first()

    @staticmethod
    def list_for_member(member_id):
        return Appointment.query.filter_by(member_id=member_id).all()

    @staticmethod
    def list_all():
        return Appointment.query.all()
