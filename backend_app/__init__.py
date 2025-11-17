from flask import Flask

from backend_app.diagnostic.routes import diagnostic_bp


def create_app() -> Flask:
    """Application factory."""
    app = Flask(__name__)
    app.register_blueprint(diagnostic_bp)
    return app
