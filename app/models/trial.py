from app.extensions import db
from datetime import datetime

class Trial(db.Model):
    __tablename__ = 'trials'

    id = db.Column(db.Integer, primary_key=True)
    soul_id = db.Column(db.Integer, db.ForeignKey('souls.id'), nullable=False)
    trial_type = db.Column(db.String(20), nullable=False)
    judge_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    evidence = db.Column(db.Text)
    verdict = db.Column(db.String(50))
    sentence = db.Column(db.Text)
    notes = db.Column(db.Text)
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)

    judge = db.relationship('User', backref='trials')

    TRIAL_TYPES = ['pre_trial', 'final_trial', 'appeal']
    VERDICTS = ['innocent', 'minor_sin', 'medium_sin', 'major_sin', 'grave_sin']

    def __repr__(self):
        return f'<Trial {self.id} for Soul {self.soul_id}>'
