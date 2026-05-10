import pytest
from datetime import datetime
from app import create_app
from app.extensions import db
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

def test_role_creation(app):
    role = Role(name='测试角色_酆都大帝', permissions=['admin'], region_scope='all')
    db.session.add(role)
    db.session.commit()
    assert role.id is not None
    assert role.has_permission('admin')

def test_user_password_hashing(app):
    role = Role(name='判官', permissions=['trial.read'])
    db.session.add(role)
    db.session.commit()

    user = User(username='judge001', full_name='钟馗', role_id=role.id)
    user.set_password('password123')
    db.session.add(user)
    db.session.commit()

    assert user.check_password('password123')
    assert not user.check_password('wrong')

def test_soul_step_advancement(app):
    soul = Soul(name='张三', death_time=datetime(2026, 5, 1, 12, 0, 0), current_step='captured')
    db.session.add(soul)
    db.session.commit()

    assert soul.current_step == 'captured'
    soul.advance_step()
    assert soul.current_step == 'registered'
