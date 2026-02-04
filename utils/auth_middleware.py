from functools import wraps
import jwt
from flask import request, jsonify
from config import SECRET_KEY

def token_requerido(f):
    @wraps(f)
    def decorador(*args, **kwargs):
        token = None
        if "Authorization" in request.headers:
            # Formato esperado: Bearer <token>
            token = request.headers["Authorization"].split(" ")[1]

        if not token:
            return jsonify({"error": "Token requerido"}), 401

        try:
            data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
            request.user = data["user"]
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token expirado"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Token inválido"}), 401

        return f(*args, **kwargs)
    return decorador
