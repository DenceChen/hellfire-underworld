from flask import Blueprint, request, jsonify
from app.services import AuditService
from flask_login import login_required


bp = Blueprint('audit', __name__, url_prefix='/api/audit')


@bp.route('/logs', methods=['GET'])
@login_required
def list_logs():
    """查询审计日志列表"""
    filters = {
        'action': request.args.get('action'),
        'object_type': request.args.get('object_type'),
        'object_id': request.args.get('object_id', type=int),
        'actor_id': request.args.get('actor_id', type=int),
        'start_date': request.args.get('start_date'),
        'end_date': request.args.get('end_date')
    }
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    # 移除None值
    filters = {k: v for k, v in filters.items() if v is not None}

    result = AuditService.query_logs(filters, page, per_page)
    return jsonify({
        'code': 200,
        'data': {
            'items': [log.to_dict() for log in result['items']],
            'total': result['total'],
            'pages': result['pages'],
            'current_page': result['current_page']
        }
    })


@bp.route('/logs/<int:log_id>', methods=['GET'])
@login_required
def get_log(log_id):
    """获取单条日志详情"""
    log = AuditService.get_log(log_id)
    if not log:
        return jsonify({'code': 404, 'message': '日志不存在'}), 404
    return jsonify({'code': 200, 'data': log.to_dict()})


@bp.route('/stats', methods=['GET'])
@login_required
def get_stats():
    """获取审计统计数据"""
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')

    stats = AuditService.get_stats(start_date, end_date)
    return jsonify({'code': 200, 'data': stats})