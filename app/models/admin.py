from app.utils.db import fetch_one

class Admin:
    def __init__(self, id, full_name, email, password):
        self.id = id
        self.full_name = full_name
        self.email = email
        self.password = password

    @staticmethod
    def get_by_email(email):
        query = "SELECT * FROM admins WHERE email = %s"
        data = fetch_one(query, (email,))
        if data:
            return Admin(
                id=data["id"],
                full_name=data["full_name"],
                email=data["email"],
                password=data["password"]
            )
        return None

    @staticmethod
    def get_by_id(admin_id):
        query = "SELECT * FROM admins WHERE id = %s"
        data = fetch_one(query, (admin_id,))
        if data:
            return Admin(
                id=data["id"],
                full_name=data["full_name"],
                email=data["email"],
                password=data["password"]
            )
        return None
