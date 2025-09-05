from marshmallow import Schema, fields


class ReimbursementSchema(Schema):
    id = fields.Int(dump_only=True)
    member_id = fields.Int()
    amount = fields.Decimal(as_string=True)
    currency = fields.Str()
    receipt_url = fields.Str()
    description = fields.Str()
    status = fields.Str()
    submitted_at = fields.DateTime()
    reviewed_by = fields.Int(allow_none=True)
    reviewed_at = fields.DateTime(allow_none=True)
