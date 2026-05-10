from app.extensions import db
from datetime import datetime

class Reincarn(db.Model):
    __tablename__ = 'reincarns'

    id = db.Column(db.Integer, primary_key=True)
    soul_id = db.Column(db.Integer, db.ForeignKey('souls.id'), nullable=False)
    forget_drink_status = db.Column(db.String(20), default='pending')
    forget_drink_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    destination = db.Column(db.String(50))
    six_realms = db.Column(db.String(50))
    handled_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    completed_at = db.Column(db.DateTime)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    forget_drink_handler = db.relationship('User', foreign_keys=[forget_drink_by], backref='forget_drinks')
    reincarn_handler = db.relationship('User', foreign_keys=[handled_by], backref='reincarns')

    SIX_REALMS = ['天人道', '人道', '阿修罗道', '畜生道', '饿鬼道', '地狱道']

    def __repr__(self):
        return f'<Reincarn for Soul {self.soul_id}>'
