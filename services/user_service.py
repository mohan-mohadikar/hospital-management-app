from repositories.user_repository import UserRepository
from models.user import UserRole


class UserService:
    """Business logic for user operations."""

    def register(self, email: str, password: str, role: str = None):
        """
        Register a new user from public/auth flow.
        Defaults to 'member' role.
        """
        if UserRepository.find_by_email(email):
            raise ValueError("Email already exists")

        if role is None:
            role = UserRole.member.value

        return UserRepository.create_user(email, password, role)

    def authenticate(self, email: str, password: str):
        """
        Authenticate a user with email and password.
        Returns user object if valid, else None.
        """
        user = UserRepository.find_by_email(email)

        if not user:
            return None

        if UserRepository.verify_password(user, password):
            return user

        return None

    def list_users(self):
        """Return all users (admin-only enforced in controller)."""
        return UserRepository.get_all()

    def get_user(self, user_id: int):
        """Get a single user by ID."""
        return UserRepository.find_by_id(user_id)

    def create_user(self, email: str, password: str, role: str):
        """
        Create a user (admin-only operation).
        """
        if UserRepository.find_by_email(email):
            raise ValueError("Email already exists")

        return UserRepository.create_user(email, password, role)

    def update_user(self, user_id: int, **kwargs):
        """
        Update user fields (admin-only operation).
        """
        user = UserRepository.find_by_id(user_id)
        if not user:
            raise ValueError("User not found")

        return UserRepository.update_user(user, **kwargs)

    def delete_user(self, user_id: int):
        """
        Delete a user (admin-only operation).
        """
        user = UserRepository.find_by_id(user_id)
        if not user:
            raise ValueError("User not found")

        UserRepository.delete_user(user)


# Create singleton instance
user_service = UserService()
