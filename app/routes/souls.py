from flask import Blueprint, request, jsonify
from app.services import SoulService
from app.utils.decorators import permission_required
from flask_login import login_required, current_user

bp = Blueprint('souls', __name__, url_prefix='/api/souls')

@bp.route('', methods=['GET'])
@login_required
def list_souls():
    filters = {
        'status': request.args.get('status'),
        'current_step': request.args.get('current_step'),
        'name': request.args.get('name')
    }
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    result = SoulService.get_souls({k: v for k, v in filters.items() if v}, page, per_page)
    return jsonify({
        'code': 200,
        'data': {
            'items': [s.to_dict() for s in result['items']],
            'total': result['total'],
            'pages': result['pages'],
            'current_page': result['current_page']
        }
    })

@bp.route('/<int:soul_id>', methods=['GET'])
@login_required
def get_soul(soul_id):
    soul = SoulService.get_soul(soul_id)
    if not soul:
        return jsonify({'code': 404, 'message': '亡魂不存在'}), 404
    return jsonify({'code': 200, 'data': soul.to_dict()})

@bp.route('', methods=['POST'])
@login_required
@permission_required('soul.create')
def create_soul():
    data = request.get_json()
    ip_address = request.remote_addr
    soul = SoulService.create_soul(data, current_user.id, ip_address)
    return jsonify({'code': 201, 'data': {'id': soul.id, 'name': soul.name}}), 201

@bp.route('/<int:soul_id>', methods=['PUT'])
@login_required
@permission_required('soul.update')
def update_soul(soul_id):
    data = request.get_json()
    ip_address = request.remote_addr
    soul = SoulService.update_soul(soul_id, data, current_user.id, ip_address)
    if not soul:
        return jsonify({'code': 404, 'message': '亡魂不存在'}), 404
    return jsonify({'code': 200, 'message': '更新成功'})

@bp.route('/<int:soul_id>', methods=['DELETE'])
@login_required
@permission_required('soul.delete')
def delete_soul(soul_id):
    success = SoulService.delete_soul(soul_id)
    if not success:
        return jsonify({'code': 404, 'message': '亡魂不存在'}), 404
    return jsonify({'code': 200, 'message': '删除成功'})

@bp.route('/<int:soul_id>/advance', methods=['POST'])
@login_required
def advance_soul(soul_id):
    ip_address = request.remote_addr
    soul = SoulService.advance_soul_step(soul_id, current_user.id, ip_address)
    if not soul:
        return jsonify({'code': 404, 'message': '亡魂不存在'}), 404
    return jsonify({'code': 200, 'data': {'current_step': soul.current_step}})
