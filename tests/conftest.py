import pytest
from app import create_app
from app.extensions import db
from app.models import Role, User

class TestConfig:
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    SECRET_KEY = 'test-secret-key'
    BCRYPT_LOG_ROUNDS = 4

@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()
        role = Role(name='酆都大帝', permissions=['admin'], region_scope='all')
        db.session.add(role)
        db.session.commit()

        user = User(username='admin', full_name='酆都大帝', role_id=role.id)
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()

        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()