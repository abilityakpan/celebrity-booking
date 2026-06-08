from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user

from . import bookings_bp
from app.blueprints.bookings.forms import BookingForm
from app.utils.db import execute_query


@bookings_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_booking():
    form = BookingForm()

    if form.validate_on_submit():
        # SAVE TO BOOKINGS TABLE
        query_booking = """
            INSERT INTO bookings 
            (user_id, full_name, email, phone, booking_type, event_date, event_time, quantity, add_ons, budget, notes, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        execute_query(
            query_booking,
            (
                current_user.id,
                form.full_name.data,
                form.email.data,
                form.phone.data,
                form.booking_type.data,
                form.event_date.data,
                form.event_time.data,
                form.quantity.data,
                form.add_ons.data,
                form.budget.data or None,
                form.notes.data,
                "pending"
            )
        )
        # SEND BOOKING SUMMARY TO ADMIN CHAT
        b_type = dict(form.booking_type.choices).get(form.booking_type.data)

        booking_summary = (
            f" NEW BOOKING REQUEST\n"
            f"--------------------------\n"
            f" Client: {form.full_name.data}\n"
            f" Type: {b_type}\n"
            f" Date: {form.event_date.data}\n"
            f" Qty: {form.quantity.data}\n"
            f"📝 Notes: {form.notes.data if form.notes.data else 'No notes provided.'}"
        )

        query_message = """
            INSERT INTO messages (user_id, message_text, sent_by)
            VALUES (%s, %s, %s)
        """
        execute_query(query_message, (current_user.id,
                      booking_summary, 'user'))

        flash("Booking request submitted and sent to Admin chat.", "success")

        # REDIRECT TO CHAT PAGE
        # This takes the user straight to the chat to see their sent request
        return redirect(url_for("chat.start_chat"))

    return render_template("bookings/create.html", form=form)
