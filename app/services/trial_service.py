from app.extensions import db
from app.models import Trial, Soul
from app.services.audit_service import AuditService
from datetime import datetime

class TrialService:
    @staticmethod
    def create_trial(soul_id, data, judge_id, user_id=None, ip_address=None):
        trial = Trial(
            soul_id=soul_id,
            trial_type=data.get('trial_type', 'pre_trial'),
            judge_id=judge_id,
            evidence=data.get('evidence'),
            status='pending'
        )
        db.session.add(trial)
        db.session.commit()

        # 记录审计日志
        if user_id:
            AuditService.record_action(
                action='created',
                actor_id=user_id,
                object_type='trial',
                object_id=trial.id,
                new_value={'soul_id': soul_id, 'trial_type': trial.trial_type},
                ip_address=ip_address
            )
        return trial

    @staticmethod
    def get_trials(filters=None, page=1, per_page=20):
        query = Trial.query
        if filters:
            if filters.get('soul_id'):
                query = query.filter_by(soul_id=filters['soul_id'])
            if filters.get('trial_type'):
                query = query.filter_by(trial_type=filters['trial_type'])
            if filters.get('status'):
                query = query.filter_by(status=filters['status'])
            if filters.get('judge_id'):
                query = query.filter_by(judge_id=filters['judge_id'])
        pagination = query.order_by(Trial.created_at.desc()).paginate(page=page, per_page=per_page)
        return {
            'items': pagination.items,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }

    @staticmethod
    def get_trial(trial_id):
        return Trial.query.get(trial_id)

    @staticmethod
    def submit_verdict(trial_id, verdict, sentence, notes=None, user_id=None, ip_address=None):
        trial = Trial.query.get(trial_id)
        if not trial:
            return None
        old_value = {'status': trial.status, 'verdict': trial.verdict}
        trial.verdict = verdict
        trial.sentence = sentence
        trial.notes = notes
        trial.status = 'completed'
        trial.updated_at = datetime.utcnow()
        db.session.commit()

        # 记录审计日志
        if user_id:
            AuditService.record_action(
                action='status_changed',
                actor_id=user_id,
                object_type='trial',
                object_id=trial.id,
                old_value=old_value,
                new_value={'status': trial.status, 'verdict': verdict, 'sentence': sentence},
                ip_address=ip_address
            )
        return trial

    @staticmethod
    def get_soul_trials(soul_id):
        return Trial.query.filter_by(soul_id=soul_id).order_by(Trial.created_at.desc()).all()
