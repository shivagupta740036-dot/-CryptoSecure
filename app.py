from flask import Flask, jsonify
from pathlib import Path

from config import Config
from extensions import db
from models import User, History


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    Path("database").mkdir(exist_ok=True)

    db.init_app(app)

    @app.route("/")
    def home():
        return """
        <h1>CryptoSecure 2.0</h1>
        <h2>Advanced Cryptography Platform</h2>
        <p>Backend and database are running!</p>
        """

    @app.route("/api/health")
    def health():
        return jsonify({
            "status": "success",
            "message": "CryptoSecure API is running",
            "database": "connected",
            "version": "2.0"
        })

    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
