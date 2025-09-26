from flask import Blueprint, request, jsonify, make_response, json
from app import db
from sqlalchemy import desc
from app.roles.models import Role
from app.utils.helpers import  token_required

roles = Blueprint('roles', __name__)


@roles.route('/api/v1/get/role', methods=['GET'])
@token_required(1,2)
def get_sites(current_user):
    try:
        role = Role.query.order_by(desc(Role.id)).all()
        role_list = []
        for role in role:
            role_list.append({
                'id': role.id,
                'role_name': role.role_name,
            })
        return jsonify({'roles': role_list}), 200
    except Exception as e:
        return make_response(jsonify({'message': f'Error: {e}', "status": "error"}), 500)
    