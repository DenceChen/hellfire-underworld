import pytest
from datetime import datetime
from app import create_app
from app.extensions import db
from app.services import SoulService, AuthService
from app.models import Role, User, Soul

@pytest.fixture
def app():
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

def test_soul_service_create(app):
    with app.app_context():
        role = Role(name='黑白无常', permissions=['soul.create'])
        db.session.add(role)
        db.session.commit()

        user = User(username='wuchang', full_name='白无常', role_id=role.id)
        user.set_password('password')
        db.session.add(user)
        db.session.commit()

        data = {
            'name': '张三',
            'death_time': '2026-05-01 12:00:00',
            'death_cause': '病故',
            'hometown': '南京'
        }
        soul = SoulService.create_soul(data, user.id)
        assert soul.id is not None
        assert soul.name == '张三'
        assert soul.current_step == 'captured'

def test_soul_service_advance_step(app):
    with app.app_context():
        role = Role(name='判官', permissions=['soul.update'])
        db.session.add(role)
        db.session.commit()

        soul = Soul(name='李四', death_time=datetime(2026, 5, 1, 12, 0, 0), current_step='captured')
        db.session.add(soul)
        db.session.commit()

        SoulService.advance_soul_step(soul.id)
        assert soul.current_step == 'registered'
