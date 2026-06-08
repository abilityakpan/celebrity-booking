from flask import render_template
from app.blueprints.main import main_bp


from flask import render_template, redirect, url_for, flash, request
from app.blueprints.main import main_bp
from app.blueprints.main.forms import DonationForm
from app.utils.db import execute_query



@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/donation", methods=["GET", "POST"])
def donation():
    form = DonationForm()

    if form.validate_on_submit():
        query = """
            INSERT INTO donations (full_name, email, amount, message, status)
            VALUES (%s, %s, %s, %s, %s)
        """
        execute_query(
            query,
            (
                form.full_name.data,
                form.email.data,
                form.amount.data,
                form.message.data,
                "pending"
            )
        )
        flash("Donation submitted successfully.", "success")
        return redirect(url_for("main.donation"))

    return render_template("donation.html", form=form)


@main_bp.route("/experiences")
def experiences():
    return render_template("experiences.html")


@main_bp.route("/travel")
def travel():
    return render_template("travel.html")


@main_bp.route("/packages")
def packages():
    return render_template("packages.html")


@main_bp.route("/b2b-booking")
def b2b_booking():
    return render_template("b2b_booking.html")