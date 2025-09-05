from extensions import db
from models.user import User
from werkzeug.security import generate_password_hash, check_password_hash


class UserRepository:
    """Encapsulates DB access for users."""

    @staticmethod
    def create_user(email: str, password: str, role: str = "member") -> User:
        hashed = generate_password_hash(password)
        user = User(email=email, password=hashed, role=role)
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def find_by_email(email: str):
        return User.query.filter_by(email=email).first()

    @staticmethod
    def find_by_id(user_id: int):
        return User.query.get(user_id)

    @staticmethod
    def get_all():
        return User.query.all()

    @staticmethod
    def update_user(user: User, **kwargs):
        for key, value in kwargs.items():
            if key == "password":
                value = generate_password_hash(value)
            setattr(user, key, value)
        db.session.commit()
        return user

    @staticmethod
    def delete_user(user: User):
        db.session.delete(user)
        db.session.commit()

    @staticmethod
    def verify_password(user: User, password: str) -> bool:
        return check_password_hash(user.password, password)
