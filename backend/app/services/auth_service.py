from app.database.mongodb import users_collection
from app.utils.security import (
    hash_password,
    verify_password,
    create_access_token,
)


def register_user(
    name: str,
    email: str,
    password: str,
    role: str = "advisor",
):

    existing = users_collection.find_one({"email": email})

    if existing:
        return None

    user = {
        "name": name,
        "email": email,
        "password": hash_password(password),
        "role": role,
    }

    users_collection.insert_one(user)

    return True


def login_user(email: str, password: str):

    user = users_collection.find_one({"email": email})

    if not user:
        return None

    if not verify_password(password, user["password"]):
        return None

    token = create_access_token(
        {
            "email": user["email"],
            "name": user["name"],
            "role": user.get("role", "advisor"),
        }
    )

    return token