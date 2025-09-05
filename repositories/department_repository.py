from extensions import db
from models.department import Department


class DepartmentRepository:
    """DB access for Department."""

    @staticmethod
    def create_department(name: str) -> Department:
        dept = Department(name=name)
        db.session.add(dept)
        db.session.commit()
        return dept

    @staticmethod
    def list_departments():
        return Department.query.all()

    @staticmethod
    def find_by_id(dept_id: int):
        return Department.query.get(dept_id)
