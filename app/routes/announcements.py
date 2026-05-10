from flask import Blueprint, request, jsonify
from app.models import Announcement
from app.extensions import db
from app.utils.decorators import permission_required
from flask_login import login_required, current_user

bp = Blueprint('announcements', __name__, url_prefix='/api/announcements')

@bp.route('', methods=['GET'])
@login_required
def list_announcements():
    announcements = Announcement.query.order_by(Announcement.created_at.desc()).limit(50).all()
    return jsonify({
        'code': 200,
        'data': [{
            'id': a.id,
            'title': a.title,
            'content': a.content,
            'priority': a.priority,
            'created_at': a.created_at.isoformat()
        } for a in announcements]
    })

@bp.route('', methods=['POST'])
@login_required
@permission_required('announcement.create')
def create_announcement():
    data = request.get_json()
    announcement = Announcement(
        title=data['title'],
        content=data['content'],
        priority=data.get('priority', 'normal'),
        target_roles=data.get('target_roles', []),
        created_by=current_user.id
    )
    db.session.add(announcement)
    db.session.commit()
    return jsonify({'code': 201, 'data': {'id': announcement.id}}), 201
