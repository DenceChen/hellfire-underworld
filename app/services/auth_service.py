from app.extensions import db
from app.models import User
from app.services.audit_service import AuditService
from flask_login import login_user, logout_user
from datetime import datetime

class AuthService:
    @staticmethod
    def login(username, password, ip_address=None):
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            user.last_login = datetime.utcnow()
            db.session.commit()
            login_user(user)

            # 记录审计日志
            AuditService.record_action(
                action='login',
                actor_id=user.id,
                object_type='user',
                object_id=user.id,
                new_value={'username': username},
                ip_address=ip_address
            )
            return user
        return None

    @staticmethod
    def logout():
        logout_user()

    @staticmethod
    def get_current_user():
        from flask_login import current_user
        if current_user.is_authenticated:
            return {
                'id': current_user.id,
                'username': current_user.username,
                'full_name': current_user.full_name,
                'role': current_user.role.name if current_user.role else None,
                'permissions': current_user.role.permissions if current_user.role else []
            }
        return None

    @staticmethod
    def change_password(user_id, old_password, new_password):
        user = User.query.get(user_id)
        if user and user.check_password(old_password):
            user.set_password(new_password)
            db.session.commit()
            return True
        return False
