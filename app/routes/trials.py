from flask import Blueprint, request, jsonify
from app.services import TrialService
from app.utils.decorators import permission_required
from flask_login import login_required, current_user

bp = Blueprint('trials', __name__, url_prefix='/api/trials')

@bp.route('', methods=['GET'])
@login_required
def list_trials():
    filters = {
        'soul_id': request.args.get('soul_id', type=int),
        'trial_type': request.args.get('trial_type'),
        'status': request.args.get('status'),
        'judge_id': request.args.get('judge_id', type=int)
    }
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    result = TrialService.get_trials({k: v for k, v in filters.items() if v}, page, per_page)
    return jsonify({
        'code': 200,
        'data': {
            'items': [{'id': t.id, 'soul_id': t.soul_id, 'trial_type': t.trial_type,
                      'verdict': t.verdict, 'status': t.status} for t in result['items']],
            'total': result['total']
        }
    })

@bp.route('/<int:trial_id>', methods=['GET'])
@login_required
def get_trial(trial_id):
    trial = TrialService.get_trial(trial_id)
    if not trial:
        return jsonify({'code': 404, 'message': '审判不存在'}), 404
    return jsonify({'code': 200, 'data': {'id': trial.id, 'verdict': trial.verdict}})

@bp.route('', methods=['POST'])
@login_required
@permission_required('trial.create')
def create_trial():
    data = request.get_json()
    trial = TrialService.create_trial(data['soul_id'], data, current_user.id)
    return jsonify({'code': 201, 'data': {'id': trial.id}}), 201

@bp.route('/<int:trial_id>/verdict', methods=['POST'])
@login_required
@permission_required('trial.update')
def submit_verdict(trial_id):
    data = request.get_json()
    trial = TrialService.submit_verdict(trial_id, data['verdict'], data.get('sentence'), data.get('notes'))
    if not trial:
        return jsonify({'code': 404, 'message': '审判不存在'}), 404
    return jsonify({'code': 200, 'message': '判决提交成功'})
