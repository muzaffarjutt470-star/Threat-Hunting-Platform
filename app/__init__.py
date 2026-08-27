from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")

    db.init_app(app)

    # Import models so SQLAlchemy registers all tables.
    from app.models import (
        Event,
        Alert,
        Indicator,
        Host,
        Incident,
    )

    # Register application blueprints.
    from app.routes.hunting import hunting_bp
    from app.routes.dashboard import dashboard_bp

    app.register_blueprint(hunting_bp)
    app.register_blueprint(dashboard_bp)

    # Create database tables.
    with app.app_context():
        db.create_all()

    @app.route("/dashboard")
    def dashboard():
        return render_template("dashboard.html")

    @app.route("/")
    def index():
        return {
            "application": "Cyber Threat Hunting Platform",
            "status": "online",
            "version": "1.0.0",
            "developer": "MUZAFFAR MUSHTAQ",
        }

    @app.route("/health")
    def health():
        return {
            "status": "healthy",
            "database": "connected",
        }

    return app
