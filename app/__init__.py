from flask import Flask, render_template
from flask_login import LoginManager
from app.extensions import db, login_manager
from flask_socketio import SocketIO
from app.config import Config
from app.models.user import User

login_manager = LoginManager()
login_manager.login_view = "auth.login"
socketio = SocketIO()
login_manager.login_message_category = "info"


@login_manager.user_loader
def load_user(user_id):
    return User.get_by_id(user_id)


def forbidden_error(error):
    return render_template("errors/403.html"), 403


def not_found_error(error):
    return render_template("errors/404.html"), 404


def internal_error(error):
    return render_template("errors/500.html"), 500


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    socketio.init_app(app)
    db.init_app(app)
    login_manager.init_app(app)

    from app.blueprints.main import main_bp
    from app.blueprints.auth import auth_bp
    from app.blueprints.bookings import bookings_bp
    from app.blueprints.payments import payments_bp
    from app.blueprints.admin import admin_bp
    from app.blueprints.chat.routes import chat_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(bookings_bp, url_prefix="/bookings")
    app.register_blueprint(payments_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(chat_bp, url_prefix='/chat')

    app.register_error_handler(403, forbidden_error)
    app.register_error_handler(404, not_found_error)
    app.register_error_handler(500, internal_error)

    return app
