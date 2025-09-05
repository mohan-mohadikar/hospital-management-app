from config import Config
from extensions import db, migrate, jwt
from logger import setup_logging
from controllers.auth_controller import auth_bp
from controllers.user_controller import users_bp
import os
from controllers.department_controller import departments_bp
from flask import Flask
from controllers.availability_controller import availability_bp
from controllers.appointment_controller import appointment_bp
from controllers.reimbursement_controller import reimb_bp


def create_app(config_class=Config):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # logging
    setup_logging(app)

    # extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # register blueprints
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(users_bp, url_prefix="/users")
    app.register_blueprint(departments_bp, url_prefix="/departments")
    app.register_blueprint(availability_bp, url_prefix="/availability")
    app.register_blueprint(appointment_bp, url_prefix="/appointments")
    app.register_blueprint(reimb_bp, url_prefix="/reimbursements")

    @app.get("/")
    def health():
        """Health check endpoint."""
        return {"status": "ok"}, 200

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
