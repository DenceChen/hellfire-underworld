from app.extensions import db
from datetime import datetime
import json


class AuditLog(db.Model):
    """审计日志模型"""
    __tablename__ = 'audit_logs'

    id = db.Column(db.Integer, primary_key=True)
    action = db.Column(db.String(50), nullable=False)  # created/updated/deleted/status_changed
    actor_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    object_type = db.Column(db.String(50), nullable=False)  # soul/trial/penalty/reincarn/user/role
    object_id = db.Column(db.Integer)
    old_value = db.Column(db.Text)  # JSON 存储旧值
    new_value = db.Column(db.Text)  # JSON 存储新值
    ip_address = db.Column(db.String(50))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    # 关系
    actor = db.relationship('User', backref='audit_logs')

    def to_dict(self):
        return {
            'id': self.id,
            'action': self.action,
            'actor_id': self.actor_id,
            'actor_name': self.actor.full_name if self.actor else None,
            'object_type': self.object_type,
            'object_id': self.object_id,
            'old_value': json.loads(self.old_value) if self.old_value else None,
            'new_value': json.loads(self.new_value) if self.new_value else None,
            'ip_address': self.ip_address,
            'timestamp': self.timestamp.strftime('%Y-%m-%d %H:%M:%S') if self.timestamp else None
        }

    def __repr__(self):
        return f'<AuditLog {self.action} {self.object_type}:{self.object_id}>'