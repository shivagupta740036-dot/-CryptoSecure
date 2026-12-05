from flask import Blueprint, request, jsonify
from flask_login import login_required

from services.signature_service import (
    generate_key_pair,
    sign_message,
    verify_signature
)

signature_bp = Blueprint(
    "signatures",
    __name__,
    url_prefix="/api/signatures"
)


@signature_bp.route("/generate", methods=["POST"])
@login_required
def generate():
    data = request.get_json(silent=True) or {}
    password = data.get("password")

    if not isinstance(password, str) or len(password) < 12:
        return jsonify({
            "success": False,
            "message": "Use a key password of at least 12 characters"
        }), 400

    try:
        keys = generate_key_pair(password)

        return jsonify({
            "success": True,
            "message": "Ed25519 key pair generated",
            "keys": keys
        })

    except Exception:
        return jsonify({
            "success": False,
            "message": "Could not generate keys"
        }), 400


@signature_bp.route("/sign", methods=["POST"])
@login_required
def sign():
    data = request.get_json(silent=True) or {}

    message = data.get("message")
    private_key = data.get("private_key")
    password = data.get("password")

    if not all(isinstance(x, str) and x for x in
               [message, private_key, password]):
        return jsonify({
            "success": False,
            "message": "Message, private key and password are required"
        }), 400

    if len(message.encode("utf-8")) > 1_000_000:
        return jsonify({
            "success": False,
            "message": "Message is too large"
        }), 413

    try:
        signature = sign_message(message, private_key, password)

        return jsonify({
            "success": True,
            "signature": signature
        })

    except Exception:
        return jsonify({
            "success": False,
            "message": "Signing failed. Check your private key and password."
        }), 400


@signature_bp.route("/verify", methods=["POST"])
@login_required
def verify():
    data = request.get_json(silent=True) or {}

    message = data.get("message")
    signature = data.get("signature")
    public_key = data.get("public_key")

    if not all(isinstance(x, str) and x for x in
               [message, signature, public_key]):
        return jsonify({
            "success": False,
            "message": "Message, signature and public key are required"
        }), 400

    if len(message.encode("utf-8")) > 1_000_000:
        return jsonify({
            "success": False,
            "message": "Message is too large"
        }), 413

    try:
        valid = verify_signature(message, signature, public_key)

        return jsonify({
            "success": True,
            "valid": valid,
            "message": (
                "Signature is valid"
                if valid else
                "Signature is invalid or the message was changed"
            )
        })

    except Exception:
        return jsonify({
            "success": False,
            "message": "Verification failed. Check the supplied data."
        }), 400
