from flask_login import UserMixin
from app.utils.db import fetch_one


class User(UserMixin):
    def __init__(self, id, username, email, role="user", is_verified=False, profile_image=None):
        self.id = id
        self.username = username
        self.email = email
        self.role = role
        self.is_verified = is_verified
        self.profile_image = profile_image

    @staticmethod
    def get_by_id(user_id):
        query = "SELECT id, username, email, role, is_verified, profile_image FROM users WHERE id = %s"
        data = fetch_one(query, (user_id,))
        if data:
            return User(
                id=data["id"],
                username=data["username"],
                email=data["email"],
                role=data.get("role", "user"),
                is_verified=bool(data.get("is_verified", 0)),
                profile_image=data.get("profile_image")
            )
        return None

    @staticmethod
    def get_by_email(email):
        query = "SELECT id, username, email, role, is_verified, profile_image FROM users WHERE email = %s"
        data = fetch_one(query, (email,))
        if data:
            return User(
                id=data["id"],
                username=data["username"],
                email=data["email"],
                role=data.get("role", "user"),
                is_verified=bool(data.get("is_verified", 0)),
                profile_image=data.get("profile_image")
            )
        return None