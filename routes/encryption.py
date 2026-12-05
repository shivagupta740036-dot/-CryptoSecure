from flask import Blueprint, request, jsonify
from flask_login import login_required

from services.aes_service import encrypt_text, decrypt_text
from services.hash_service import generate_hash

encryption_bp = Blueprint(
    "encryption",
    __name__,
    url_prefix="/api/security"
)


@encryption_bp.route("/encrypt-text", methods=["POST"])
@login_required
def encrypt_message():
    data = request.get_json(silent=True) or {}

    text = data.get("text")
    password = data.get("password")

    if not isinstance(text, str) or not text:
        return jsonify({
            "success": False,
            "message": "Please enter text to encrypt"
        }), 400

    if len(text.encode("utf-8")) > 1_000_000:
        return jsonify({
            "success": False,
            "message": "Text is too large"
        }), 413

    if not isinstance(password, str) or len(password) < 12:
        return jsonify({
            "success": False,
            "message": "Encryption password must be at least 12 characters"
        }), 400

    result = encrypt_text(text, password)

    return jsonify({
        "success": True,
        "message": "Encryption successful",
        "data": result
    }), 200


@encryption_bp.route("/decrypt-text", methods=["POST"])
@login_required
def decrypt_message():
    data = request.get_json(silent=True) or {}

    encrypted_data = data.get("data")
    password = data.get("password")

    if not isinstance(encrypted_data, dict):
        return jsonify({
            "success": False,
            "message": "Invalid encrypted data"
        }), 400

    if not isinstance(password, str) or not password:
        return jsonify({
            "success": False,
            "message": "Please enter your encryption password"
        }), 400

    try:
        plaintext = decrypt_text(encrypted_data, password)

        return jsonify({
            "success": True,
            "message": "Decryption successful",
            "text": plaintext
        }), 200

    except Exception:
        return jsonify({
            "success": False,
            "message": "Decryption failed. Check your password or encrypted data."
        }), 400


@encryption_bp.route("/hash", methods=["POST"])
@login_required
def create_hash():
    data = request.get_json(silent=True) or {}

    text = data.get("text")
    algorithm = data.get("algorithm", "sha256")

    if not isinstance(text, str):
        return jsonify({
            "success": False,
            "message": "Please provide text"
        }), 400

    if len(text.encode("utf-8")) > 1_000_000:
        return jsonify({
            "success": False,
            "message": "Text is too large"
        }), 413

    try:
        result = generate_hash(text, algorithm)

        return jsonify({
            "success": True,
            "algorithm": algorithm,
            "hash": result
        }), 200

    except ValueError as error:
        return jsonify({
            "success": False,
            "message": str(error)
        }), 400
