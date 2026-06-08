from flask_wtf import FlaskForm
from wtforms import StringField, DecimalField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length, NumberRange

class DonationForm(FlaskForm):
    full_name = StringField("Full Name", validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    amount = DecimalField("Amount", validators=[DataRequired(), NumberRange(min=1)], places=2)
    message = TextAreaField("Message", validators=[Length(max=1000)])
    submit = SubmitField("Donate Now")