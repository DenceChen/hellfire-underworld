from app.extensions import db
from datetime import datetime

class Role(db.Model):
    __tablename__ = 'roles'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    permissions = db.Column(db.JSON, nullable=False, default=list)
    region_scope = db.Column(db.String(100), default='all')
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    users = db.relationship('User', backref='role', lazy='dynamic')

    def has_permission(self, permission):
        if 'admin' in self.permissions:
            return True
        return permission in self.permissions

    def __repr__(self):
        return f'<Role {self.name}>'
