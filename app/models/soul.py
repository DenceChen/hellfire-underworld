from app.extensions import db
from datetime import datetime

class Soul(db.Model):
    __tablename__ = 'souls'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    death_time = db.Column(db.DateTime, nullable=False)
    death_cause = db.Column(db.String(100))
    hometown = db.Column(db.String(200))
    identity_number = db.Column(db.String(50))
    captured_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    registered_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    current_step = db.Column(db.String(50), nullable=False, default='captured')
    status = db.Column(db.String(20), default='pending')
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)

    # 关系
    capturer = db.relationship('User', foreign_keys=[captured_by], backref='captured_souls')
    registrar = db.relationship('User', foreign_keys=[registered_by], backref='registered_souls')
    trials = db.relationship('Trial', backref='soul', lazy='dynamic')
    penalties = db.relationship('Penalty', backref='soul', lazy='dynamic')
    reincarn = db.relationship('Reincarn', backref='soul', uselist=False)

    STEPS = ['captured', 'registered', 'pre_trial', 'final_trial', 'sentenced', 'under_penalty', 'forget_drink', 'reincarnated']
    STATUSES = ['pending', 'under_trial', 'under_penalty', 'awaiting_reincarnation', 'reincarnated', 'trapped']

    def advance_step(self):
        current_index = self.STEPS.index(self.current_step)
        if current_index < len(self.STEPS) - 1:
            self.current_step = self.STEPS[current_index + 1]

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'death_time': self.death_time.strftime('%Y-%m-%d %H:%M:%S') if self.death_time else None,
            'death_cause': self.death_cause,
            'hometown': self.hometown,
            'current_step': self.current_step,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }

    def __repr__(self):
        return f'<Soul {self.name}>'
