from flask import Blueprint, jsonify
from app.models import Soul, Trial, Penalty, User
from app.extensions import db
from flask_login import login_required
from sqlalchemy import func

bp = Blueprint('dashboard', __name__, url_prefix='/api/dashboard')

@bp.route('/stats', methods=['GET'])
@login_required
def get_stats():
    total_souls = db.session.query(func.count(Soul.id)).scalar()
    pending_souls = db.session.query(func.count(Soul.id)).filter(Soul.status == 'pending').scalar()
    under_trial = db.session.query(func.count(Soul.id)).filter(Soul.status == 'under_trial').scalar()
    under_penalty = db.session.query(func.count(Soul.id)).filter(Soul.status == 'under_penalty').scalar()
    reincarnated = db.session.query(func.count(Soul.id)).filter(Soul.status == 'reincarnated').scalar()

    total_users = db.session.query(func.count(User.id)).scalar()
    total_trials = db.session.query(func.count(Trial.id)).scalar()
    total_penalties = db.session.query(func.count(Penalty.id)).scalar()

    return jsonify({
        'code': 200,
        'data': {
            'souls': {
                'total': total_souls,
                'pending': pending_souls,
                'under_trial': under_trial,
                'under_penalty': under_penalty,
                'reincarnated': reincarnated
            },
            'users': total_users,
            'trials': total_trials,
            'penalties': total_penalties
        }
    })

@bp.route('/pending', methods=['GET'])
@login_required
def get_pending():
    pending_souls = Soul.query.filter(Soul.status.in_(['pending', 'under_trial', 'awaiting_reincarnation'])).limit(10).all()
    return jsonify({
        'code': 200,
        'data': [{
            'id': s.id,
            'name': s.name,
            'current_step': s.current_step,
            'status': s.status
        } for s in pending_souls]
    })
