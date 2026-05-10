from flask import Blueprint, request, jsonify
from app.services import UserService
from app.utils.decorators import permission_required
from flask_login import login_required, current_user

bp = Blueprint('users', __name__, url_prefix='/api/users')

@bp.route('', methods=['GET'])
@login_required
def list_users():
    filters = {
        'role_id': request.args.get('role_id', type=int),
        'status': request.args.get('status'),
        'region': request.args.get('region')
    }
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    result = UserService.get_users({k: v for k, v in filters.items() if v}, page, per_page)
    return jsonify({
        'code': 200,
        'data': {
            'items': [{'id': u.id, 'username': u.username, 'full_name': u.full_name,
                      'role': u.role.name if u.role else None, 'status': u.status,
                      'region': u.region, 'created_at': u.created_at.isoformat()} for u in result['items']],
            'total': result['total'],
            'pages': result['pages'],
            'current_page': result['current_page']
        }
    })

@bp.route('/<int:user_id>', methods=['GET'])
@login_required
def get_user(user_id):
    user = UserService.get_user(user_id)
    if not user:
        return jsonify({'code': 404, 'message': '用户不存在'}), 404
    return jsonify({
        'code': 200,
        'data': {
            'id': user.id,
            'username': user.username,
            'full_name': user.full_name,
            'role': user.role.name if user.role else None,
            'role_id': user.role_id,
            'status': user.status,
            'region': user.region,
            'created_at': user.created_at.isoformat()
        }
    })

@bp.route('', methods=['POST'])
@login_required
@permission_required('user.create')
def create_user():
    data = request.get_json()
    user, error = UserService.create_user(data)
    if error:
        return jsonify({'code': 400, 'message': error}), 400
    return jsonify({
        'code': 201,
        'data': {'id': user.id, 'username': user.username}
    }), 201

@bp.route('/<int:user_id>', methods=['PUT'])
@login_required
@permission_required('user.update')
def update_user(user_id):
    data = request.get_json()
    user = UserService.update_user(user_id, data)
    if not user:
        return jsonify({'code': 404, 'message': '用户不存在'}), 404
    return jsonify({'code': 200, 'message': '更新成功'})

@bp.route('/<int:user_id>', methods=['DELETE'])
@login_required
@permission_required('user.delete')
def delete_user(user_id):
    success = UserService.delete_user(user_id)
    if not success:
        return jsonify({'code': 404, 'message': '用户不存在'}), 404
    return jsonify({'code': 200, 'message': '删除成功'})
