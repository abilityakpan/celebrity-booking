from flask import render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
import requests

from app.blueprints.payments import payments_bp
from app.utils.db import fetch_one, execute_query


@payments_bp.route("/home")
@login_required
def index():
    return render_template("payments/index.html")


@payments_bp.route("/checkout/<int:booking_id>", methods=["GET"])
@login_required
def checkout(booking_id):
    booking = fetch_one(
        "SELECT * FROM bookings WHERE id = %s AND user_id = %s",
        (booking_id, current_user.id)
    )

    if not booking:
        flash("Booking not found.", "danger")
        return redirect(url_for("main.index"))

    return render_template("payments/checkout.html", booking=booking)


@payments_bp.route("/success")
@login_required
def payment_success():
    return render_template("payments/success.html")


@payments_bp.route("/failed")
@login_required
def payment_failed():
    return render_template("payments/failed.html")


@payments_bp.route("/paystack/initiate/<int:booking_id>", methods=["POST"])
@login_required
def initiate_paystack(booking_id):
    booking = fetch_one(
        "SELECT * FROM bookings WHERE id = %s AND user_id = %s",
        (booking_id, current_user.id)
    )

    if not booking:
        flash("Booking not found.", "danger")
        return redirect(url_for("main.index"))

    amount = 5000
    headers = {
        "Authorization": f"Bearer {current_app.config['PAYSTACK_SECRET_KEY']}",
        "Content-Type": "application/json"
    }

    payload = {
        "email": booking["email"],
        "amount": amount * 100,
        "callback_url": url_for("payments.verify_paystack", booking_id=booking_id, _external=True)
    }

    response = requests.post(
        "https://api.paystack.co/transaction/initialize",
        json=payload,
        headers=headers
    )

    data = response.json()

    if data.get("status"):
        return redirect(data["data"]["authorization_url"])

    flash("Unable to initialize payment.", "danger")
    return redirect(url_for("payments.checkout", booking_id=booking_id))


@payments_bp.route("/paystack/verify/<int:booking_id>")
@login_required
def verify_paystack(booking_id):
    reference = request.args.get("reference")
    if not reference:
        flash("Missing payment reference.", "danger")
        return redirect(url_for("payments.checkout", booking_id=booking_id))

    headers = {
        "Authorization": f"Bearer {current_app.config['PAYSTACK_SECRET_KEY']}"
    }

    response = requests.get(
        f"https://api.paystack.co/transaction/verify/{reference}",
        headers=headers
    )
    data = response.json()

    if data.get("status") and data["data"]["status"] == "success":
        execute_query(
            """
            INSERT INTO payments (booking_id, provider, reference, amount, currency, payment_status, split_type, refund_status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (booking_id, "paystack", reference, 5000, "NGN", "paid", "deposit", "none")
        )

        execute_query(
            "UPDATE bookings SET status = %s WHERE id = %s",
            ("confirmed", booking_id)
        )

        flash("Payment verified successfully.", "success")
        return redirect(url_for("main.index"))

    flash("Payment verification failed.", "danger")
    return redirect(url_for("payments.checkout", booking_id=booking_id))