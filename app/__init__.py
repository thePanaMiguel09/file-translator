from flask import Flask
from .routes.info import info_bp
from .routes.conversion import conversion_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.register_blueprint(info_bp)
    app.register_blueprint(conversion_bp)
    return app
