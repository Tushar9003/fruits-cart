from flask import request, make_response, jsonify, json
from datetime import datetime, timedelta
from functools import wraps
from app import db
from app.users.models import User
import jwt
import os
from enum import Enum
from PIL import Image
import io


class Status(Enum):
    DELETED = 0
    DRAFT = 1
    PUBLISHED = 2


class RoleEnum(Enum):
    ADMIN = (1,)
    CREATOR = (2,)
    FAN = 3


def generate_user_jwt_token(user_id, days=365):
    payload = {
        'user_id': user_id,
        'exp': datetime.utcnow() + timedelta(days=days)  # Expiry time for the token
    }
    token = jwt.encode(payload, os.getenv('JWT_SECRET'), algorithm='HS256')
    return token


def token_required(*roles):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            token = request.headers.get('Authorization')
            if not token:
                return make_response(jsonify({"message": "Login required!"}), 401)
            try:
                token = token.split(' ')[1]
                data = jwt.decode(token, os.getenv('JWT_SECRET'), algorithms=['HS256'])
                current_user = User.query.filter_by(id=data['user_id']).first()
                if not current_user:
                    raise Exception("User not found")
                if roles and current_user.role_id not in roles:
                    return make_response(jsonify({"message": "Unauthorized access!"}), 403)
            except jwt.ExpiredSignatureError:
                return make_response(jsonify({"message": "Expired token!"}), 401)
            except jwt.InvalidTokenError:
                return make_response(jsonify({"message": "Invalid token!"}), 401)
            except Exception as e:
                return make_response(jsonify({"message": "Error decoding token: {}".format(str(e))}), 401)
            return f(current_user, *args, **kwargs)

        return wrapper

    return decorator

