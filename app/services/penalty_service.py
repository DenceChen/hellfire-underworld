from app.extensions import db
from app.models import Penalty, Soul
from datetime import datetime, date

class PenaltyService:
    @staticmethod
    def create_penalty(soul_id, data):
        penalty = Penalty(
            soul_id=soul_id,
            penalty_type=data['penalty_type'],
            duration_days=data.get('duration_days'),
            status='pending'
        )
        db.session.add(penalty)
        db.session.commit()
        return penalty

    @staticmethod
    def get_penalties(filters=None, page=1, per_page=20):
        query = Penalty.query
        if filters:
            if filters.get('soul_id'):
                query = query.filter_by(soul_id=filters['soul_id'])
            if filters.get('status'):
                query = query.filter_by(status=filters['status'])
            if filters.get('penalty_type'):
                query = query.filter_by(penalty_type=filters['penalty_type'])
        pagination = query.order_by(Penalty.created_at.desc()).paginate(page=page, per_page=per_page)
        return {
            'items': pagination.items,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }

    @staticmethod
    def execute_penalty(penalty_id, executor_id):
        penalty = Penalty.query.get(penalty_id)
        if not penalty:
            return None
        penalty.status = 'executing'
        penalty.executed_by = executor_id
        penalty.start_date = date.today()
        if penalty.duration_days:
            from datetime import timedelta
            penalty.end_date = penalty.start_date + timedelta(days=penalty.duration_days)
        db.session.commit()
        return penalty

    @staticmethod
    def complete_penalty(penalty_id, notes=None):
        penalty = Penalty.query.get(penalty_id)
        if not penalty:
            return None
        penalty.status = 'completed'
        penalty.notes = notes
        penalty.updated_at = datetime.utcnow()
        db.session.commit()
        return penalty

    @staticmethod
    def get_soul_penalties(soul_id):
        return Penalty.query.filter_by(soul_id=soul_id).order_by(Penalty.created_at.desc()).all()
