import jwt
import datetime
from flask import Blueprint, request, jsonify
from config import SECRET_KEY

auth_bp = Blueprint("auth_bp", __name__)

USUARIO = "admin"
PASSWORD = "1234"

@auth_bp.route("/login", methods=["POST"])
def login_post():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if username == USUARIO and password == PASSWORD:
        token = jwt.encode(
            {
                "user": username,
                "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
            },
            SECRET_KEY,
            algorithm="HS256"
        )
        return jsonify({"token": token})
    return jsonify({"error": "Credenciales inválidas"}), 401
