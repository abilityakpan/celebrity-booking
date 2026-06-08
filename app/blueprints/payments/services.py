import uuid
import requests
from flask import current_app


def generate_reference(prefix="PAY"):
    return f"{prefix}-{uuid.uuid4().hex[:12].upper()}"


def initialize_paystack_payment(email, amount, callback_url):
    headers = {
        "Authorization": f"Bearer {current_app.config['PAYSTACK_SECRET_KEY']}",
        "Content-Type": "application/json"
    }

    payload = {
        "email": email,
        "amount": int(amount * 100),
        "callback_url": callback_url,
        "reference": generate_reference("PS")
    }

    response = requests.post(
        "https://api.paystack.co/transaction/initialize",
        json=payload,
        headers=headers,
        timeout=30
    )
    return response.json()


def verify_paystack_payment(reference):
    headers = {
        "Authorization": f"Bearer {current_app.config['PAYSTACK_SECRET_KEY']}"
    }

    response = requests.get(
        f"https://api.paystack.co/transaction/verify/{reference}",
        headers=headers,
        timeout=30
    )
    return response.json()


def generate_flutterwave_reference():
    return generate_reference("FW")