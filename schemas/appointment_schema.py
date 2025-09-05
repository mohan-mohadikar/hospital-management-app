from marshmallow import Schema, fields


class AppointmentSchema(Schema):
    id = fields.Int(dump_only=True)
    member_id = fields.Int()
    doctor_id = fields.Int()
    availability_id = fields.Int()
    booked_at = fields.DateTime()
