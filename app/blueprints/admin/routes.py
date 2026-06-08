from functools import wraps

from flask import render_template, redirect, url_for, flash, session
from werkzeug.security import check_password_hash

from app.blueprints.admin import admin_bp
from app.blueprints.admin.forms import AdminLoginForm
from app.models.admin import Admin
from app.extensions import db


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if session.get("admin_id") is None:
            return redirect(url_for("admin.login"))
        return view_func(*args, **kwargs)
    return wrapper


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    form = AdminLoginForm()

    if form.validate_on_submit():
        admin = Admin.get_by_email(form.email.data)

        if admin is not None and admin.password is not None and form.password.data is not None:
            # ensure password is not None before calling check_password_hash
            if check_password_hash(admin.password, form.password.data):
                session.clear()
                session["admin_id"] = admin.id
                session["admin_name"] = admin.full_name
                session["admin_email"] = admin.email
                flash("Admin login successful.", "success")
                return redirect(url_for("admin.dashboard"))

        flash("Invalid admin email or password.", "danger")

    return render_template("admin/login.html", form=form)


@admin_bp.route("/logout")
def logout():
    session.clear()
    flash("Admin logged out successfully.", "info")
    return redirect(url_for("admin.login"))


@admin_bp.route("/")
@admin_required
def dashboard():
    return render_template("admin/dashboard.html")


@admin_bp.route("/bookings")
@admin_required
def bookings():
    result = db.session.execute("""
        SELECT id, client_name, booking_type, booking_date, booking_time, status
        FROM bookings
        ORDER BY id DESC
    """)
    bookings_list = [dict(row) for row in result.mappings().all()]
    return render_template("admin/bookings.html", bookings=bookings_list)


@admin_bp.route("/bookings/<int:booking_id>/view")
@admin_required
def view_booking(booking_id):
    result = db.session.execute("""
        SELECT *
        FROM bookings
        WHERE id = :booking_id
    """, {"booking_id": booking_id})
    booking = result.mappings().first()

    if booking is None:
        flash("Booking not found.", "danger")
        return redirect(url_for("admin.bookings"))

    return render_template("admin/view_booking.html", booking=booking)


@admin_bp.route("/bookings/<int:booking_id>/approve")
@admin_required
def approve_booking(booking_id):
    db.session.execute("""
        UPDATE bookings
        SET status = 'approved'
        WHERE id = :booking_id
    """, {"booking_id": booking_id})
    db.session.commit()

    flash(f"Booking #{booking_id} approved successfully.", "success")
    return redirect(url_for("admin.bookings"))


@admin_bp.route("/bookings/<int:booking_id>/reject")
@admin_required
def reject_booking(booking_id):
    db.session.execute("""
        UPDATE bookings
        SET status = 'rejected'
        WHERE id = :booking_id
    """, {"booking_id": booking_id})
    db.session.commit()

    flash(f"Booking #{booking_id} rejected successfully.", "danger")
    return redirect(url_for("admin.bookings"))


@admin_bp.route("/users")
@admin_required
def users():
    return render_template("admin/users.html")


@admin_bp.route("/payments")
@admin_required
def payments():
    return render_template("admin/payments.html")


@admin_bp.route("/reports")
@admin_required
def reports():
    return render_template("admin/reports.html")


@admin_bp.route("/settings")
@admin_required
def settings():
    return render_template("admin/settings.html")