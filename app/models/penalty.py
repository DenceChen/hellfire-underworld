from app.extensions import db
from datetime import datetime

class Penalty(db.Model):
    __tablename__ = 'penalties'

    id = db.Column(db.Integer, primary_key=True)
    soul_id = db.Column(db.Integer, db.ForeignKey('souls.id'), nullable=False)
    penalty_type = db.Column(db.String(50), nullable=False)
    duration_days = db.Column(db.Integer)
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    status = db.Column(db.String(20), default='pending')
    executed_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)

    executor = db.relationship('User', backref='executed_penalties')

    PENALTY_TYPES = [
        '活大地狱', '黑绳大地狱', '肉虫大地狱', '叫唤大地狱', '大叫唤大地狱',
        '枉死大地狱', '炙热大地狱', '碓捣大地狱', '唇冻大地狱', '啤裂大地狱',
        '油锅地狱', '刀山地狱', '铁树地狱', '蒸笼地狱', '奈何桥'
    ]

    def __repr__(self):
        return f'<Penalty {self.penalty_type} for Soul {self.soul_id}>'
