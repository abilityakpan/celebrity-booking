from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, IntegerField, TextAreaField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Length, NumberRange, Optional


class BookingForm(FlaskForm):
    full_name = StringField("Full Name", validators=[
                            DataRequired(), Length(min=3, max=100)])
    email = StringField("Email", validators=[
                        DataRequired(), Length(min=6, max=120)])
    phone = StringField("Phone Number", validators=[
                        DataRequired(), Length(min=7, max=20)])

    booking_type = SelectField(
        "Booking Type",
        choices=[
            ("standard", "Standard Pass"),
            ("vip", "VIP Experience"),
            ("elite", "Elite Access"),
            ("silver", "Silver Package"),
            ("gold", "Gold Package"),
            ("platinum", "Platinum Package"),
            ("b2b", "Celebrity Booking for Brand")
        ],
        validators=[DataRequired()]
    )

    event_date = StringField("Event Date", validators=[DataRequired()])
    event_time = SelectField(
        "Time Slot",
        choices=[
            ("09:00", "09:00 AM"),
            ("11:00", "11:00 AM"),
            ("13:00", "01:00 PM"),
            ("15:00", "03:00 PM"),
            ("17:00", "05:00 PM"),
            ("19:00", "07:00 PM")
        ],
        validators=[DataRequired()]
    )

    quantity = IntegerField("Quantity", validators=[
                            DataRequired(), NumberRange(min=1, max=10)])
    add_ons = SelectField(
        "Add-ons",
        choices=[
            ("none", "No Add-ons"),
            ("photo", "Extra Photo Session"),
            ("video", "Video Shoutout"),
            ("pickup", "Airport Pickup"),
            ("hotel", "Hotel Booking Bundle"),
            ("fasttrack", "Fast-track Airport Service"),
            ("jet", "Private Jet Request")
        ],
        validators=[DataRequired()]
    )

    budget = SelectField(
        "Budget Range",
        choices=[
            ("low", "Under $1,000"),
            ("mid", "$1,000 - $5,000"),
            ("high", "$5,000 - $20,000"),
            ("premium", "$20,000+")
        ],
        validators=[Optional()]
    )

    notes = TextAreaField("Additional Notes", validators=[
                          Optional(), Length(max=500)])
    agree_policy = BooleanField(
        "I agree to the booking and refund policy", validators=[DataRequired()])
    submit = SubmitField("Continue Booking")
