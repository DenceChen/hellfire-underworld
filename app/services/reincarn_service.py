from app.extensions import db
from app.models import Reincarn, Soul
from datetime import datetime

class ReincarnService:
    @staticmethod
    def create_reincarn(soul_id, user_id):
        existing = Reincarn.query.filter_by(soul_id=soul_id).first()
        if existing:
            return existing
        reincarn = Reincarn(
            soul_id=soul_id,
            forget_drink_by=user_id,
            handled_by=user_id,
            forget_drink_status='pending'
        )
        db.session.add(reincarn)
        db.session.commit()
        return reincarn

    @staticmethod
    def get_reincarns(filters=None, page=1, per_page=20):
        query = Reincarn.query
        if filters:
            if filters.get('soul_id'):
                query = query.filter_by(soul_id=filters['soul_id'])
            if filters.get('status'):
                query = query.filter_by(forget_drink_status=filters['status'])
            if filters.get('six_realms'):
                query = query.filter_by(six_realms=filters['six_realms'])
        pagination = query.order_by(Reincarn.created_at.desc()).paginate(page=page, per_page=per_page)
        return {
            'items': pagination.items,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }

    @staticmethod
    def get_reincarn(reincarn_id):
        return Reincarn.query.get(reincarn_id)

    @staticmethod
    def get_soul_reincarn(soul_id):
        return Reincarn.query.filter_by(soul_id=soul_id).first()

    @staticmethod
    def execute_forget_drink(reincarn_id, user_id):
        reincarn = Reincarn.query.get(reincarn_id)
        if not reincarn:
            return None
        reincarn.forget_drink_status = 'completed'
        reincarn.forget_drink_by = user_id
        db.session.commit()
        return reincarn

    @staticmethod
    def execute_reincarnate(reincarn_id, six_realms, destination, user_id):
        reincarn = Reincarn.query.get(reincarn_id)
        if not reincarn:
            return None
        reincarn.six_realms = six_realms
        reincarn.destination = destination
        reincarn.handled_by = user_id
        reincarn.completed_at = datetime.utcnow()
        db.session.commit()

        soul = Soul.query.get(reincarn.soul_id)
        if soul:
            soul.current_step = 'reincarnated'
            soul.status = 'reincarnated'
            db.session.commit()
        return reincarn
