from flask import Blueprint, request, jsonify
from app.services import ReincarnService
from app.utils.decorators import permission_required
from flask_login import login_required, current_user

bp = Blueprint('reincarns', __name__, url_prefix='/api/reincarns')

@bp.route('', methods=['GET'])
@login_required
def list_reincarns():
    filters = {
        'soul_id': request.args.get('soul_id', type=int),
        'status': request.args.get('status'),
        'six_realms': request.args.get('six_realms')
    }
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    result = ReincarnService.get_reincarns({k: v for k, v in filters.items() if v}, page, per_page)
    return jsonify({'code': 200, 'data': {'items': [], 'total': result['total']}})

@bp.route('', methods=['POST'])
@login_required
@permission_required('reincarn.create')
def create_reincarn():
    data = request.get_json()
    reincarn = ReincarnService.create_reincarn(data['soul_id'], current_user.id)
    return jsonify({'code': 201, 'data': {'id': reincarn.id}}), 201

@bp.route('/<int:reincarn_id>/forget', methods=['POST'])
@login_required
@permission_required('reincarn.execute')
def execute_forget(reincarn_id):
    reincarn = ReincarnService.execute_forget_drink(reincarn_id, current_user.id)
    if not reincarn:
        return jsonify({'code': 404, 'message': '记录不存在'}), 404
    return jsonify({'code': 200, 'message': '消忆完成'})

@bp.route('/<int:reincarn_id>/reincarnate', methods=['POST'])
@login_required
@permission_required('reincarn.execute')
def execute_reincarnate(reincarn_id):
    data = request.get_json() or {}
    reincarn = ReincarnService.execute_reincarnate(
        reincarn_id,
        data.get('six_realms'),
        data.get('destination'),
        current_user.id
    )
    if not reincarn:
        return jsonify({'code': 404, 'message': '记录不存在'}), 404
    return jsonify({'code': 200, 'message': '投胎完成'})
