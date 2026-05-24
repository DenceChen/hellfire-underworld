from app.extensions import db
from app.models import Soul
from app.services.audit_service import AuditService
from datetime import datetime

class SoulService:
    @staticmethod
    def create_soul(data, user_id, ip_address=None):
        death_time = data['death_time']
        if isinstance(death_time, str):
            death_time = datetime.strptime(death_time, '%Y-%m-%d %H:%M:%S')
        soul = Soul(
            name=data['name'],
            death_time=death_time,
            death_cause=data.get('death_cause'),
            hometown=data.get('hometown'),
            identity_number=data.get('identity_number'),
            captured_by=user_id,
            registered_by=user_id,
            current_step='captured',
            status='pending'
        )
        db.session.add(soul)
        db.session.commit()

        # 记录审计日志
        AuditService.record_action(
            action='created',
            actor_id=user_id,
            object_type='soul',
            object_id=soul.id,
            new_value=soul.to_dict(),
            ip_address=ip_address
        )
        return soul

    @staticmethod
    def get_souls(filters=None, page=1, per_page=20):
        query = Soul.query
        if filters:
            if filters.get('status'):
                query = query.filter_by(status=filters['status'])
            if filters.get('current_step'):
                query = query.filter_by(current_step=filters['current_step'])
            if filters.get('name'):
                query = query.filter(Soul.name.contains(filters['name']))
        pagination = query.order_by(Soul.created_at.desc()).paginate(page=page, per_page=per_page)
        return {
            'items': pagination.items,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }

    @staticmethod
    def get_soul(soul_id):
        return Soul.query.get(soul_id)

    @staticmethod
    def update_soul(soul_id, data, user_id=None, ip_address=None):
        soul = Soul.query.get(soul_id)
        if not soul:
            return None
        old_value = soul.to_dict()
        for key, value in data.items():
            if hasattr(soul, key):
                setattr(soul, key, value)
        db.session.commit()

        # 记录审计日志
        if user_id:
            AuditService.record_action(
                action='updated',
                actor_id=user_id,
                object_type='soul',
                object_id=soul.id,
                old_value=old_value,
                new_value=soul.to_dict(),
                ip_address=ip_address
            )
        return soul

    @staticmethod
    def advance_soul_step(soul_id, user_id=None, ip_address=None):
        soul = Soul.query.get(soul_id)
        if not soul:
            return None
        old_value = soul.to_dict()
        old_step = soul.current_step
        soul.advance_step()
        if soul.current_step == 'registered':
            soul.status = 'under_trial'
        elif soul.current_step == 'under_penalty':
            soul.status = 'under_penalty'
        elif soul.current_step == 'forget_drink':
            soul.status = 'awaiting_reincarnation'
        elif soul.current_step == 'reincarnated':
            soul.status = 'reincarnated'
        db.session.commit()

        # 记录审计日志
        if user_id:
            AuditService.record_action(
                action='status_changed',
                actor_id=user_id,
                object_type='soul',
                object_id=soul.id,
                old_value={'current_step': old_step},
                new_value={'current_step': soul.current_step},
                ip_address=ip_address
            )
        return soul

    @staticmethod
    def delete_soul(soul_id):
        soul = Soul.query.get(soul_id)
        if soul:
            db.session.delete(soul)
            db.session.commit()
            return True
        return False
