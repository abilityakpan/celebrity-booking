# Celebrity Experiences Booking Platform

A premium Flask-based booking platform for celebrity experiences, meet & greet sessions, event packages, luxury travel add-ons, and B2B celebrity booking requests.

## Features

- User authentication and roles.
- Meet & greet booking system.
- Time-slot booking and limited ticket access.
- Digital QR passes.
- Add-ons for photos, videos, airport pickup, hotel bundles, and private jet requests.
- Full experience packages: Silver, Gold, Platinum.
- B2B celebrity booking inquiries for brands.
- Admin dashboard for approvals and verification.
- MySQL support for XAMPP.
- Premium dark UI with Bootstrap 5.

## Tech Stack

- Python
- Flask
- Flask-Login
- Flask-WTF
- PyMySQL
- MySQL / XAMPP
- Bootstrap 5
- HTML, CSS, JavaScript

## Project Structure

```text
celebrity-booking/
├── app/
├── database/
├── requirements.txt
├── run.py
└── README.md
```

## Installation

### 1. Clone the project
```bash
git clone https://github.com/abilityakpan/celebrity-booking.git
cd celebrity-booking
```

### 2. Create virtual environment
```bash
python -m venv venv
```

### 3. Activate virtual environment

#### Windows
```bash
venv\Scripts\activate
```

#### Mac/Linux
```bash
source venv/bin/activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Create the database
Import `database/schema.sql` into MySQL using phpMyAdmin or the MySQL console.

### 6. Create a `.env` file
```env
SECRET_KEY=your-secret-key
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DB=celebrity_booking
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your-email
MAIL_PASSWORD=your-email-password
PAYSTACK_SECRET_KEY=your-paystack-key
FLUTTERWAVE_SECRET_KEY=your-flutterwave-key
UPLOAD_FOLDER=app/static/uploads
```

### 7. Run the application
```bash
python run.py
```

## Notes

- This project uses direct MySQL access with XAMPP.
- Authentication is handled with Flask-Login.
- Booking forms are protected with CSRF via Flask-WTF.
- Admin pages are limited to `admin` and `manager` roles.

## Next Steps

- Connect payment gateways.
- Add QR code generation.
- Build booking approval workflow.
- Add notification emails and SMS.
- Create customer dashboard and admin reports.