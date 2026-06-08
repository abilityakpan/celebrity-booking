from flask import Blueprint  # type: ignore[reportMissingImports]

auth_bp = Blueprint("auth", __name__)

from app.blueprints.auth import routes