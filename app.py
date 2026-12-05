from flask import Flask, jsonify
from pathlib import Path

from config import Config
from extensions import db
from models import User, History
from routes.auth import auth_bp, login_manager
from routes.encryption import encryption_bp
from routes.signatures import signature_bp


def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)

    Path("database").mkdir(exist_ok=True)

    app.config.update(
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=not app.debug
    )

    db.init_app(app)

    login_manager.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(encryption_bp)
    app.register_blueprint(signature_bp)

    @app.route("/")
    def home():
        return jsonify({
            "name": "CryptoSecure",
            "version": "2.0",
            "status": "running"
        })

    @app.route("/api/health")
    def health():
        return jsonify({
            "status": "success",
            "message": "CryptoSecure API is running"
        })

    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
