# from flask import Blueprint

# admin_bp = Blueprint("admin", __name__)

# from app.blueprints.admin import routes

from flask import Blueprint

admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)

from . import routes


# from flask import Blueprint

# admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

# from . import routes
