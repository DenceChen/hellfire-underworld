from flask import Blueprint, request, jsonify
from app.services import AuthService
from flask_login import login_required, current_user

bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'code': 400, 'message': '用户名和密码不能为空'}), 400

    ip_address = request.remote_addr
    user = AuthService.login(username, password, ip_address)
    if user:
        return jsonify({
            'code': 200,
            'data': {
                'id': user.id,
                'username': user.username,
                'full_name': user.full_name,
                'role': user.role.name if user.role else None,
                'permissions': user.role.permissions if user.role else []
            }
        })
    return jsonify({'code': 401, 'message': '用户名或密码错误'}), 401

@bp.route('/logout', methods=['POST'])
@login_required
def logout():
    AuthService.logout()
    return jsonify({'code': 200, 'message': '登出成功'})

@bp.route('/me', methods=['GET'])
@login_required
def me():
    user_data = AuthService.get_current_user()
    return jsonify({'code': 200, 'data': user_data})

@bp.route('/password', methods=['PUT'])
@login_required
def change_password():
    data = request.get_json()
    old_password = data.get('old_password')
    new_password = data.get('new_password')

    if not old_password or not new_password:
        return jsonify({'code': 400, 'message': '密码不能为空'}), 400

    success = AuthService.change_password(current_user.id, old_password, new_password)
    if success:
        return jsonify({'code': 200, 'message': '密码修改成功'})
    return jsonify({'code': 400, 'message': '原密码错误'}), 400
