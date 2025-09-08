from app import create_app
from extensions import db
from repositories.user_repository import UserRepository

app = create_app()
with app.app_context():
    if not UserRepository.find_by_email("admin@example.com"):
        UserRepository.create_user("admin@example.com", "adminpass", "admin")
        print("Created admin@example.com")
    else:
        print("Admin exists")
