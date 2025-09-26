from flask import Blueprint, request, jsonify,make_response
from werkzeug.security import generate_password_hash, check_password_hash
from app.utils.helpers import token_required
from app import db
from models import User
import base64

users = Blueprint("users", __name__)

# ✅ Create User
@users.route("/users", methods=["POST"])
@token_required(1, 2, 3)
def create_user():
  try:
      data = request.get_json()

      if not data.get("password"):
          return jsonify({"error": "Password is required"}), 400

      hashed_password = generate_password_hash(data["password"])

      user_img = None
      if data.get("user_img"):
          try:
              user_img = base64.b64decode(data["user_img"])
          except Exception:
              return jsonify({"error": "Invalid base64 image"}), 400

      new_user = User(
          role_id=data["role_id"],
          user_name=data.get("user_name"),
          user_email=data["user_email"],
          user_phone=data.get("user_phone"),
          user_address=data.get("user_address"),
          password=hashed_password,
          user_img=user_img,
          img_content_type=data.get("img_content_type"), 
      )

      db.session.add(new_user)
      db.session.commit()

      return jsonify({"message": "User created successfully", "user_id": new_user.user_id}), 200
  except Exception as e :
    return make_response(jsonify({'message': f'error create user', 'args': e.args, "status": "error"}), 500)
