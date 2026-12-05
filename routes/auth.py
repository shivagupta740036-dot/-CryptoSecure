import re

from flask import Blueprint, request, jsonify, session
from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)

from extensions import db
from models.user import User

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")

login_manager = LoginManager()


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json(silent=True) or {}

    username = data.get("username", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not username or not email or not password:
        return jsonify({
            "success": False,
            "message": "All fields are required"
        }), 400

    if len(username) < 3 or len(username) > 80:
        return jsonify({
            "success": False,
            "message": "Username must be 3 to 80 characters"
        }), 400

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return jsonify({
            "success": False,
            "message": "Invalid email address"
        }), 400

    if len(password) < 12:
        return jsonify({
            "success": False,
            "message": "Password must contain at least 12 characters"
        }), 400

    existing_user = db.session.execute(
        db.select(User).filter_by(email=email)
    ).scalar_one_or_none()

    if existing_user:
        return jsonify({
            "success": False,
            "message": "Email already registered"
        }), 409

    user = User(username=username, email=email)
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Registration successful"
    }), 201


@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json(silent=True) or {}

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    user = db.session.execute(
        db.select(User).filter_by(email=email)
    ).scalar_one_or_none()

    if not user or not user.check_password(password):
        return jsonify({
            "success": False,
            "message": "Invalid email or password"
        }), 401

    login_user(user)

    return jsonify({
        "success": True,
        "message": "Login successful",
        "username": user.username
    })


@auth_bp.route("/profile", methods=["GET"])
@login_required
def profile():

    return jsonify({
        "success": True,
        "username": current_user.username,
        "email": current_user.email
    })


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():

    logout_user()

    return jsonify({
        "success": True,
        "message": "Logout successful"
    })
