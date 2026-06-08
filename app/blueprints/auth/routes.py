from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user  # type: ignore[import]

try:
    from werkzeug.security import generate_password_hash, check_password_hash
except ImportError:
    import binascii
    import hashlib
    import hmac
    import os

    def generate_password_hash(password: str) -> str:
        salt = os.urandom(16)
        key = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100000)
        return binascii.hexlify(salt + key).decode("utf-8")

    def check_password_hash(stored_hash: str, password: str) -> bool:
        raw = binascii.unhexlify(stored_hash.encode("utf-8"))
        salt, key = raw[:16], raw[16:]
        check = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100000)
        return hmac.compare_digest(key, check)

from app.blueprints.auth import auth_bp
from app.blueprints.auth.forms import RegisterForm, LoginForm, ForgotPasswordForm
from app.models.user import User
from app.utils.db import fetch_one, execute_query


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = RegisterForm()
    if form.validate_on_submit():
        existing_user = User.get_by_email(form.email.data)
        if existing_user:
            flash("Email already exists. Please log in.", "warning")
            return redirect(url_for("auth.login"))

        hashed_password = generate_password_hash(form.password.data)

        query = """
            INSERT INTO users (username, email, password, role, is_verified, profile_image)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        execute_query(
            query,
            (
                form.username.data,
                form.email.data,
                hashed_password,
                "user",
                0,
                None
            )
        )

        flash("Account created successfully. Please log in.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = LoginForm()
    if form.validate_on_submit():
        user_data = fetch_one("SELECT * FROM users WHERE email = %s", (form.email.data,))
        if not user_data or not check_password_hash(user_data["password"], form.password.data):
            flash("Invalid email or password.", "danger")
            return render_template("auth/login.html", form=form)

        user = User(
            id=user_data["id"],
            username=user_data["username"],
            email=user_data["email"],
            role=user_data.get("role", "user"),
            is_verified=bool(user_data.get("is_verified", 0)),
            profile_image=user_data.get("profile_image")
        )
        login_user(user, remember=form.remember.data)

        flash("Welcome back.", "success")
        next_page = request.args.get("next")
        return redirect(next_page or url_for("main.index"))

    return render_template("auth/login.html", form=form)


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("main.index"))


@auth_bp.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    form = ForgotPasswordForm()
    if form.validate_on_submit():
        flash("If the email exists, a reset link will be sent.", "info")
        return redirect(url_for("auth.login"))

    return render_template("auth/forgot_password.html", form=form)