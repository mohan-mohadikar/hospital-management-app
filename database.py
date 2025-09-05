"""
Database initialization and session helpers for SQLAlchemy.
"""
from extensions import db


def init_db(app):
    """
    Initialize the SQLAlchemy database with the Flask app.
    This attaches the app context to db.
    """
    db.init_app(app)


def reset_database(app):
    """
    Drop and recreate all tables. (For development/testing only.)
    """
    with app.app_context():
        db.drop_all()
        db.create_all()
