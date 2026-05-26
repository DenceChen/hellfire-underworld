from flask import Blueprint, request, jsonify
from app.services import PenaltyService
from app.utils.decorators import permission_required
from flask_login import login_required, current_user

bp = Blueprint('penalties', __name__, url_prefix='/api/penalties')

@bp.route('', methods=['GET'])
@login_required
def list_penalties():
    filters = {
        'soul_id': request.args.get('soul_id', type=int),
        'status': request.args.get('status'),
        'penalty_type': request.args.get('penalty_type')
    }
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    result = PenaltyService.get_penalties({k: v for k, v in filters.items() if v}, page, per_page)
    return jsonify({'code': 200, 'data': {'items': [], 'total': result['total']}})

@bp.route('', methods=['POST'])
@login_required
@permission_required('penalty.create')
def create_penalty():
    data = request.get_json()
    penalty = PenaltyService.create_penalty(data['soul_id'], data)
    return jsonify({'code': 201, 'data': {'id': penalty.id}}), 201

@bp.route('/<int:penalty_id>/execute', methods=['POST'])
@login_required
@permission_required('penalty.execute')
def execute_penalty(penalty_id):
    penalty = PenaltyService.execute_penalty(penalty_id, current_user.id)
    if not penalty:
        return jsonify({'code': 404, 'message': '刑罚不存在'}), 404
    return jsonify({'code': 200, 'message': '执行开始'})

@bp.route('/<int:penalty_id>/complete', methods=['POST'])
@login_required
@permission_required('penalty.execute')
def complete_penalty(penalty_id):
    data = request.get_json() or {}
    penalty = PenaltyService.complete_penalty(penalty_id, data.get('notes'))
    if not penalty:
        return jsonify({'code': 404, 'message': '刑罚不存在'}), 404
    return jsonify({'code': 200, 'message': '执行完成'})
