# 地府管理系统 - 实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 构建完整的地府管理系统，支持 20+ 角色、多流程亡魂管理、完整 CRUD、权限控制和 E2E 测试

**Architecture:** Flask 分层架构（Blueprints + Services + SQLAlchemy ORM），前端 HTML5+JS SPA，SQLite 数据库

**Tech Stack:** Python 3.11, Flask, SQLAlchemy, Flask-Login, bcrypt, pytest, Playwright

---

## 文件结构

```
地狱火/
├── app/
│   ├── __init__.py              # Flask 应用工厂
│   ├── config.py                # 配置
│   ├── extensions.py            # Flask 扩展
│   ├── models/                  # 数据模型
│   │   ├── __init__.py
│   │   ├── role.py              # 角色模型
│   │   ├── user.py              # 用户模型
│   │   ├── soul.py              # 亡魂模型
│   │   ├── trial.py             # 审判模型
│   │   ├── penalty.py           # 刑罚模型
│   │   ├── reincarn.py          # 投胎模型
│   │   └── announcement.py      # 公告模型
│   ├── services/                # 业务逻辑
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── soul_service.py
│   │   ├── trial_service.py
│   │   ├── penalty_service.py
│   │   ├── reincarn_service.py
│   │   └── user_service.py
│   ├── routes/                  # API 路由
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── souls.py
│   │   ├── trials.py
│   │   ├── penalties.py
│   │   ├── reincarns.py
│   │   ├── users.py
│   │   ├── dashboard.py
│   │   └── announcements.py
│   ├── utils/                   # 工具函数
│   │   ├── __init__.py
│   │   └── decorators.py        # 权限装饰器
│   └── static/                  # 前端资源
│       ├── css/style.css
│       └── js/
│           ├── api.js
│           ├── app.js
│           ├── auth.js
│           ├── dashboard.js
│           ├── souls.js
│           ├── trials.js
│           ├── penalties.js
│           ├── reincarns.js
│           └── users.js
├── tests/                       # 测试
│   ├── conftest.py
│   ├── test_models.py
│   ├── test_services.py
│   ├── test_routes.py
│   └── e2e/
│       ├── conftest.py
│       ├── test_login.py
│       ├── test_soul_flow.py
│       └── test_admin.py
├── docs/
│   ├── specs/
│   │   └── 2026-05-10-underworld-management-system-design.md
│   └── plans/
│       └── 2026-05-10-underworld-management-system-plan.md
├── migrations/
├── requirements.txt
├── init_db.py
├── run.py
└── README.md
```

---

## 阶段一：项目基础设施

### Task 1: 项目初始化与依赖

**Files:**
- Create: `地狱火/requirements.txt`
- Create: `地狱火/run.py`
- Create: `地狱火/init_db.py`
- Create: `地狱火/app/__init__.py`
- Create: `地狱火/app/config.py`
- Create: `地狱火/app/extensions.py`

- [ ] **Step 1: 创建 requirements.txt**

```
Flask==3.0.0
Flask-SQLAlchemy==3.1.1
Flask-Login==0.6.3
Flask-WTF==1.2.1
WTForms==3.1.1
bcrypt==4.1.2
pytest==7.4.3
pytest-flask==1.3.0
playwright==1.40.0
python-dotenv==1.0.0
```

- [ ] **Step 2: 创建 Flask 应用工厂 app/__init__.py**

```python
from flask import Flask
from app.extensions import db, login_manager
from app.config import Config

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)

    from app.routes import auth, souls, trials, penalties, reincarns, users, dashboard, announcements
    app.register_blueprint(auth.bp)
    app.register_blueprint(souls.bp)
    app.register_blueprint(trials.bp)
    app.register_blueprint(penalties.bp)
    app.register_blueprint(reincarns.bp)
    app.register_blueprint(users.bp)
    app.register_blueprint(dashboard.bp)
    app.register_blueprint(announcements.bp)

    return app
```

- [ ] **Step 3: 创建配置文件 app/config.py**

```python
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'underworld-secret-key-2026'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///underworld.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    BCRYPT_LOG_ROUNDS = 12
```

- [ ] **Step 4: 创建扩展文件 app/extensions.py**

```python
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
```

- [ ] **Step 5: 创建 run.py**

```python
from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
```

- [ ] **Step 6: 创建 init_db.py（数据库初始化脚本）**

```python
from app import create_app
from app.extensions import db

def init_database():
    app = create_app()
    with app.app_context():
        db.create_all()
        print("数据库初始化完成!")

if __name__ == '__main__':
    init_database()
```

- [ ] **Step 7: 提交代码**

```bash
cd /Users/airboom/Desktop/opencode/地狱火
git init
git add requirements.txt run.py init_db.py app/
git commit -m "feat: 项目初始化 - Flask 应用工厂结构"
```

---

### Task 2: 数据模型

**Files:**
- Create: `地狱火/app/models/__init__.py`
- Create: `地狱火/app/models/role.py`
- Create: `地狱火/app/models/user.py`
- Create: `地狱火/app/models/soul.py`
- Create: `地狱火/app/models/trial.py`
- Create: `地狱火/app/models/penalty.py`
- Create: `地狱火/app/models/reincarn.py`
- Create: `地狱火/app/models/announcement.py`
- Create: `地狱火/tests/test_models.py`

- [ ] **Step 1: 创建角色模型 app/models/role.py**

```python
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
```

- [ ] **Step 2: 创建用户模型 app/models/user.py**

```python
from app.extensions import db
from flask_login import UserMixin
from datetime import datetime
import bcrypt

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role_id = db.Column(db.Integer, db.ForeignKey('roles.id'))
    full_name = db.Column(db.String(100), nullable=False)
    region = db.Column(db.String(100))
    status = db.Column(db.String(20), default='active')
    last_login = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def check_password(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))

    def has_permission(self, permission):
        if not self.role:
            return False
        return self.role.has_permission(permission)

    def can_access_region(self, region):
        if self.role and self.role.region_scope == 'all':
            return True
        if self.region == region:
            return True
        return False

    def __repr__(self):
        return f'<User {self.username}>'
```

- [ ] **Step 3: 创建亡魂模型 app/models/soul.py**

```python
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

    def __repr__(self):
        return f'<Soul {self.name}>'
```

- [ ] **Step 4: 创建审判模型 app/models/trial.py**

```python
from app.extensions import db
from datetime import datetime

class Trial(db.Model):
    __tablename__ = 'trials'

    id = db.Column(db.Integer, primary_key=True)
    soul_id = db.Column(db.Integer, db.ForeignKey('souls.id'), nullable=False)
    trial_type = db.Column(db.String(20), nullable=False)  # pre_trial, final_trial, appeal
    judge_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    evidence = db.Column(db.Text)
    verdict = db.Column(db.String(50))  # innocent, minor_sin, medium_sin, major_sin, grave_sin
    sentence = db.Column(db.Text)
    notes = db.Column(db.Text)
    status = db.Column(db.String(20), default='pending')  # pending, in_progress, completed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)

    judge = db.relationship('User', backref='trials')

    TRIAL_TYPES = ['pre_trial', 'final_trial', 'appeal']
    VERDICTS = ['innocent', 'minor_sin', 'medium_sin', 'major_sin', 'grave_sin']

    def __repr__(self):
        return f'<Trial {self.id} for Soul {self.soul_id}>'
```

- [ ] **Step 5: 创建刑罚模型 app/models/penalty.py**

```python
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
    status = db.Column(db.String(20), default='pending')  # pending, executing, completed, reduced, exempted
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
```

- [ ] **Step 6: 创建投胎模型 app/models/reincarn.py**

```python
from app.extensions import db
from datetime import datetime

class Reincarn(db.Model):
    __tablename__ = 'reincarns'

    id = db.Column(db.Integer, primary_key=True)
    soul_id = db.Column(db.Integer, db.ForeignKey('souls.id'), nullable=False)
    forget_drink_status = db.Column(db.String(20), default='pending')  # pending, in_progress, completed
    forget_drink_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    destination = db.Column(db.String(50))
    six_realms = db.Column(db.String(50))  # 天人道, 人道, 阿修罗道, 畜生道, 饿鬼道, 地狱道
    handled_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    completed_at = db.Column(db.DateTime)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    forget_drink_handler = db.relationship('User', foreign_keys=[forget_drink_by], backref='forget_drinks')
    reincarn_handler = db.relationship('User', foreign_keys=[handled_by], backref='reincarns')

    SIX_REALMS = ['天人道', '人道', '阿修罗道', '畜生道', '饿鬼道', '地狱道']

    def __repr__(self):
        return f'<Reincarn for Soul {self.soul_id}>'
```

- [ ] **Step 7: 创建公告模型 app/models/announcement.py**

```python
from app.extensions import db
from datetime import datetime

class Announcement(db.Model):
    __tablename__ = 'announcements'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    priority = db.Column(db.String(20), default='normal')  # low, normal, high, urgent
    target_roles = db.Column(db.JSON, default=list)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    creator = db.relationship('User', backref='announcements')

    def __repr__(self):
        return f'<Announcement {self.title}>'
```

- [ ] **Step 8: 创建模型测试 tests/test_models.py**

```python
import pytest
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
    role = Role(name='酆都大帝', permissions=['admin'], region_scope='all')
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
    soul = Soul(name='张三', death_time='2026-05-01 12:00:00', current_step='captured')
    db.session.add(soul)
    db.session.commit()

    assert soul.current_step == 'captured'
    soul.advance_step()
    assert soul.current_step == 'registered'
```

- [ ] **Step 9: 运行测试验证**

```bash
cd /Users/airboom/Desktop/opencode/地狱火
pip install -r requirements.txt
pytest tests/test_models.py -v
```

- [ ] **Step 10: 提交代码**

```bash
git add app/models/ tests/test_models.py
git commit -m "feat: 添加数据模型 - Role, User, Soul, Trial, Penalty, Reincarn, Announcement"
```

---

### Task 3: 服务层 (Business Logic)

**Files:**
- Create: `地狱火/app/services/__init__.py`
- Create: `地狱火/app/services/auth_service.py`
- Create: `地狱火/app/services/soul_service.py`
- Create: `地狱火/app/services/trial_service.py`
- Create: `地狱火/app/services/penalty_service.py`
- Create: `地狱火/app/services/reincarn_service.py`
- Create: `地狱火/app/services/user_service.py`
- Create: `地狱火/app/utils/decorators.py`
- Create: `地狱火/tests/test_services.py`

- [ ] **Step 1: 创建权限装饰器 app/utils/decorators.py**

```python
from functools import wraps
from flask import abort
from flask_login import current_user

def permission_required(permission):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                abort(401)
            if not current_user.has_permission(permission):
                abort(403)
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def region_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            abort(401)
        return f(*args, **kwargs)
    return decorated_function
```

- [ ] **Step 2: 创建认证服务 app/services/auth_service.py**

```python
from app.extensions import db
from app.models import User
from flask_login import login_user, logout_user
from datetime import datetime

class AuthService:
    @staticmethod
    def login(username, password):
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            user.last_login = datetime.utcnow()
            db.session.commit()
            login_user(user)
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
```

- [ ] **Step 3: 创建亡魂服务 app/services/soul_service.py**

```python
from app.extensions import db
from app.models import Soul
from datetime import datetime

class SoulService:
    @staticmethod
    def create_soul(data, user_id):
        soul = Soul(
            name=data['name'],
            death_time=datetime.strptime(data['death_time'], '%Y-%m-%d %H:%M:%S'),
            death_cause=data.get('death_cause'),
            hometown=data.get('hometown'),
            identity_number=data.get('identity_number'),
            captured_by=user_id,
            registered_by=user_id,
            current_step='captured',
            status='pending'
        )
        db.session.add(soul)
        db.session.commit()
        return soul

    @staticmethod
    def get_souls(filters=None, page=1, per_page=20):
        query = Soul.query
        if filters:
            if filters.get('status'):
                query = query.filter_by(status=filters['status'])
            if filters.get('current_step'):
                query = query.filter_by(current_step=filters['current_step'])
            if filters.get('name'):
                query = query.filter(Soul.name.contains(filters['name']))
        pagination = query.order_by(Soul.created_at.desc()).paginate(page=page, per_page=per_page)
        return {
            'items': pagination.items,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }

    @staticmethod
    def get_soul(soul_id):
        return Soul.query.get(soul_id)

    @staticmethod
    def update_soul(soul_id, data):
        soul = Soul.query.get(soul_id)
        if not soul:
            return None
        for key, value in data.items():
            if hasattr(soul, key):
                setattr(soul, key, value)
        db.session.commit()
        return soul

    @staticmethod
    def advance_soul_step(soul_id):
        soul = Soul.query.get(soul_id)
        if not soul:
            return None
        soul.advance_step()
        if soul.current_step == 'registered':
            soul.status = 'under_trial'
        elif soul.current_step == 'under_penalty':
            soul.status = 'under_penalty'
        elif soul.current_step == 'forget_drink':
            soul.status = 'awaiting_reincarnation'
        elif soul.current_step == 'reincarnated':
            soul.status = 'reincarnated'
        db.session.commit()
        return soul

    @staticmethod
    def delete_soul(soul_id):
        soul = Soul.query.get(soul_id)
        if soul:
            db.session.delete(soul)
            db.session.commit()
            return True
        return False
```

- [ ] **Step 4: 创建审判服务 app/services/trial_service.py**

```python
from app.extensions import db
from app.models import Trial, Soul
from datetime import datetime

class TrialService:
    @staticmethod
    def create_trial(soul_id, data, judge_id):
        trial = Trial(
            soul_id=soul_id,
            trial_type=data['trial_type'],
            judge_id=judge_id,
            evidence=data.get('evidence'),
            status='pending'
        )
        db.session.add(trial)
        db.session.commit()
        return trial

    @staticmethod
    def get_trials(filters=None, page=1, per_page=20):
        query = Trial.query
        if filters:
            if filters.get('soul_id'):
                query = query.filter_by(soul_id=filters['soul_id'])
            if filters.get('trial_type'):
                query = query.filter_by(trial_type=filters['trial_type'])
            if filters.get('status'):
                query = query.filter_by(status=filters['status'])
            if filters.get('judge_id'):
                query = query.filter_by(judge_id=filters['judge_id'])
        pagination = query.order_by(Trial.created_at.desc()).paginate(page=page, per_page=per_page)
        return {
            'items': pagination.items,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }

    @staticmethod
    def get_trial(trial_id):
        return Trial.query.get(trial_id)

    @staticmethod
    def submit_verdict(trial_id, verdict, sentence, notes=None):
        trial = Trial.query.get(trial_id)
        if not trial:
            return None
        trial.verdict = verdict
        trial.sentence = sentence
        trial.notes = notes
        trial.status = 'completed'
        trial.updated_at = datetime.utcnow()
        db.session.commit()
        return trial

    @staticmethod
    def get_soul_trials(soul_id):
        return Trial.query.filter_by(soul_id=soul_id).order_by(Trial.created_at.desc()).all()
```

- [ ] **Step 5: 创建刑罚服务 app/services/penalty_service.py**

```python
from app.extensions import db
from app.models import Penalty, Soul
from datetime import datetime, date

class PenaltyService:
    @staticmethod
    def create_penalty(soul_id, data):
        penalty = Penalty(
            soul_id=soul_id,
            penalty_type=data['penalty_type'],
            duration_days=data.get('duration_days'),
            status='pending'
        )
        db.session.add(penalty)
        db.session.commit()
        return penalty

    @staticmethod
    def get_penalties(filters=None, page=1, per_page=20):
        query = Penalty.query
        if filters:
            if filters.get('soul_id'):
                query = query.filter_by(soul_id=filters['soul_id'])
            if filters.get('status'):
                query = query.filter_by(status=filters['status'])
            if filters.get('penalty_type'):
                query = query.filter_by(penalty_type=filters['penalty_type'])
        pagination = query.order_by(Penalty.created_at.desc()).paginate(page=page, per_page=per_page)
        return {
            'items': pagination.items,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }

    @staticmethod
    def execute_penalty(penalty_id, executor_id):
        penalty = Penalty.query.get(penalty_id)
        if not penalty:
            return None
        penalty.status = 'executing'
        penalty.executed_by = executor_id
        penalty.start_date = date.today()
        if penalty.duration_days:
            from datetime import timedelta
            penalty.end_date = penalty.start_date + timedelta(days=penalty.duration_days)
        db.session.commit()
        return penalty

    @staticmethod
    def complete_penalty(penalty_id, notes=None):
        penalty = Penalty.query.get(penalty_id)
        if not penalty:
            return None
        penalty.status = 'completed'
        penalty.notes = notes
        penalty.updated_at = datetime.utcnow()
        db.session.commit()
        return penalty

    @staticmethod
    def get_soul_penalties(soul_id):
        return Penalty.query.filter_by(soul_id=soul_id).order_by(Penalty.created_at.desc()).all()
```

- [ ] **Step 6: 创建投胎服务 app/services/reincarn_service.py**

```python
from app.extensions import db
from app.models import Reincarn, Soul
from datetime import datetime

class ReincarnService:
    @staticmethod
    def create_reincarn(soul_id, user_id):
        existing = Reincarn.query.filter_by(soul_id=soul_id).first()
        if existing:
            return existing
        reincarn = Reincarn(
            soul_id=soul_id,
            forget_drink_by=user_id,
            handled_by=user_id,
            status='pending'
        )
        db.session.add(reincarn)
        db.session.commit()
        return reincarn

    @staticmethod
    def get_reincarns(filters=None, page=1, per_page=20):
        query = Reincarn.query
        if filters:
            if filters.get('soul_id'):
                query = query.filter_by(soul_id=filters['soul_id'])
            if filters.get('status'):
                query = query.filter_by(forget_drink_status=filters['status'])
            if filters.get('six_realms'):
                query = query.filter_by(six_realms=filters['six_realms'])
        pagination = query.order_by(Reincarn.created_at.desc()).paginate(page=page, per_page=per_page)
        return {
            'items': pagination.items,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }

    @staticmethod
    def get_reincarn(reincarn_id):
        return Reincarn.query.get(reincarn_id)

    @staticmethod
    def get_soul_reincarn(soul_id):
        return Reincarn.query.filter_by(soul_id=soul_id).first()

    @staticmethod
    def execute_forget_drink(reincarn_id, user_id):
        reincarn = Reincarn.query.get(reincarn_id)
        if not reincarn:
            return None
        reincarn.forget_drink_status = 'completed'
        reincarn.forget_drink_by = user_id
        db.session.commit()
        return reincarn

    @staticmethod
    def execute_reincarnate(reincarn_id, six_realms, destination, user_id):
        reincarn = Reincarn.query.get(reincarn_id)
        if not reincarn:
            return None
        reincarn.six_realms = six_realms
        reincarn.destination = destination
        reincarn.handled_by = user_id
        reincarn.completed_at = datetime.utcnow()
        db.session.commit()

        soul = Soul.query.get(reincarn.soul_id)
        if soul:
            soul.current_step = 'reincarnated'
            soul.status = 'reincarnated'
            db.session.commit()
        return reincarn
```

- [ ] **Step 7: 创建用户服务 app/services/user_service.py**

```python
from app.extensions import db
from app.models import User, Role

class UserService:
    @staticmethod
    def create_user(data):
        existing = User.query.filter_by(username=data['username']).first()
        if existing:
            return None, "用户名已存在"
        user = User(
            username=data['username'],
            full_name=data['full_name'],
            role_id=data.get('role_id'),
            region=data.get('region')
        )
        user.set_password(data['password'])
        db.session.add(user)
        db.session.commit()
        return user, None

    @staticmethod
    def get_users(filters=None, page=1, per_page=20):
        query = User.query
        if filters:
            if filters.get('role_id'):
                query = query.filter_by(role_id=filters['role_id'])
            if filters.get('status'):
                query = query.filter_by(status=filters['status'])
            if filters.get('region'):
                query = query.filter_by(region=filters['region'])
        pagination = query.order_by(User.created_at.desc()).paginate(page=page, per_page=per_page)
        return {
            'items': pagination.items,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }

    @staticmethod
    def get_user(user_id):
        return User.query.get(user_id)

    @staticmethod
    def update_user(user_id, data):
        user = User.query.get(user_id)
        if not user:
            return None
        for key, value in data.items():
            if key == 'password':
                user.set_password(value)
            elif hasattr(user, key):
                setattr(user, key, value)
        db.session.commit()
        return user

    @staticmethod
    def delete_user(user_id):
        user = User.query.get(user_id)
        if user:
            db.session.delete(user)
            db.session.commit()
            return True
        return False

    @staticmethod
    def get_user_performance(user_id, start_date=None, end_date=None):
        user = User.query.get(user_id)
        if not user:
            return None
        performance = {
            'user_id': user_id,
            'username': user.username,
            'full_name': user.full_name,
            'role': user.role.name if user.role else None,
            'captured_count': len(user.captured_souls) if hasattr(user, 'captured_souls') else 0,
            'registered_count': len(user.registered_souls) if hasattr(user, 'registered_souls') else 0,
            'trials_count': len(user.trials) if hasattr(user, 'trials') else 0,
        }
        return performance
```

- [ ] **Step 8: 创建服务层测试 tests/test_services.py**

```python
import pytest
from app import create_app
from app.extensions import db
from app.services import SoulService, TrialService, AuthService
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

        soul = Soul(name='李四', death_time='2026-05-01 12:00:00', current_step='captured')
        db.session.add(soul)
        db.session.commit()

        SoulService.advance_soul_step(soul.id)
        assert soul.current_step == 'registered'
```

- [ ] **Step 9: 运行测试验证**

```bash
pytest tests/test_services.py -v
```

- [ ] **Step 10: 提交代码**

```bash
git add app/services/ app/utils/ tests/test_services.py
git commit -m "feat: 添加服务层 - 业务逻辑封装"
```

---

## 阶段二：后端 API

### Task 4: 认证与用户管理 API

**Files:**
- Create: `地狱火/app/routes/__init__.py`
- Create: `地狱火/app/routes/auth.py`
- Create: `地狱火/app/routes/users.py`
- Create: `地狱火/tests/test_routes.py`

- [ ] **Step 1: 创建路由蓝图初始化 app/routes/__init__.py**

```python
from flask import Blueprint

def register_blueprints(app):
    from . import auth, users, souls, trials, penalties, reincarns, dashboard, announcements
    app.register_blueprint(auth.bp)
    app.register_blueprint(users.bp)
    app.register_blueprint(souls.bp)
    app.register_blueprint(trials.bp)
    app.register_blueprint(penalties.bp)
    app.register_blueprint(reincarns.bp)
    app.register_blueprint(dashboard.bp)
    app.register_blueprint(announcements.bp)
```

- [ ] **Step 2: 创建认证路由 app/routes/auth.py**

```python
from flask import Blueprint, request, jsonify
from app.services import AuthService
from flask_login import login_required, current_user

bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'code': 400, 'message': '用户名和密码不能为空'}), 400

    user = AuthService.login(username, password)
    if user:
        return jsonify({
            'code': 200,
            'data': {
                'id': user.id,
                'username': user.username,
                'full_name': user.full_name,
                'role': user.role.name if user.role else None,
                'permissions': user.role.permissions if user.role else []
            }
        })
    return jsonify({'code': 401, 'message': '用户名或密码错误'}), 401

@bp.route('/logout', methods=['POST'])
@login_required
def logout():
    AuthService.logout()
    return jsonify({'code': 200, 'message': '登出成功'})

@bp.route('/me', methods=['GET'])
@login_required
def me():
    user_data = AuthService.get_current_user()
    return jsonify({'code': 200, 'data': user_data})

@bp.route('/password', methods=['PUT'])
@login_required
def change_password():
    data = request.get_json()
    old_password = data.get('old_password')
    new_password = data.get('new_password')

    if not old_password or not new_password:
        return jsonify({'code': 400, 'message': '密码不能为空'}), 400

    success = AuthService.change_password(current_user.id, old_password, new_password)
    if success:
        return jsonify({'code': 200, 'message': '密码修改成功'})
    return jsonify({'code': 400, 'message': '原密码错误'}), 400
```

- [ ] **Step 3: 创建用户管理路由 app/routes/users.py**

```python
from flask import Blueprint, request, jsonify
from app.services import UserService
from app.utils.decorators import permission_required
from flask_login import login_required, current_user

bp = Blueprint('users', __name__, url_prefix='/api/users')

@bp.route('', methods=['GET'])
@login_required
def list_users():
    filters = {
        'role_id': request.args.get('role_id', type=int),
        'status': request.args.get('status'),
        'region': request.args.get('region')
    }
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    result = UserService.get_users({k: v for k, v in filters.items() if v}, page, per_page)
    return jsonify({
        'code': 200,
        'data': {
            'items': [{'id': u.id, 'username': u.username, 'full_name': u.full_name,
                      'role': u.role.name if u.role else None, 'status': u.status,
                      'region': u.region, 'created_at': u.created_at.isoformat()} for u in result['items']],
            'total': result['total'],
            'pages': result['pages'],
            'current_page': result['current_page']
        }
    })

@bp.route('/<int:user_id>', methods=['GET'])
@login_required
def get_user(user_id):
    user = UserService.get_user(user_id)
    if not user:
        return jsonify({'code': 404, 'message': '用户不存在'}), 404
    return jsonify({
        'code': 200,
        'data': {
            'id': user.id,
            'username': user.username,
            'full_name': user.full_name,
            'role': user.role.name if user.role else None,
            'role_id': user.role_id,
            'status': user.status,
            'region': user.region,
            'created_at': user.created_at.isoformat()
        }
    })

@bp.route('', methods=['POST'])
@login_required
@permission_required('user.create')
def create_user():
    data = request.get_json()
    user, error = UserService.create_user(data)
    if error:
        return jsonify({'code': 400, 'message': error}), 400
    return jsonify({
        'code': 201,
        'data': {'id': user.id, 'username': user.username}
    }), 201

@bp.route('/<int:user_id>', methods=['PUT'])
@login_required
@permission_required('user.update')
def update_user(user_id):
    data = request.get_json()
    user = UserService.update_user(user_id, data)
    if not user:
        return jsonify({'code': 404, 'message': '用户不存在'}), 404
    return jsonify({'code': 200, 'message': '更新成功'})

@bp.route('/<int:user_id>', methods=['DELETE'])
@login_required
@permission_required('user.delete')
def delete_user(user_id):
    success = UserService.delete_user(user_id)
    if not success:
        return jsonify({'code': 404, 'message': '用户不存在'}), 404
    return jsonify({'code': 200, 'message': '删除成功'})

@bp.route('/<int:user_id>/performance', methods=['GET'])
@login_required
def get_performance(user_id):
    performance = UserService.get_user_performance(user_id)
    if not performance:
        return jsonify({'code': 404, 'message': '用户不存在'}), 404
    return jsonify({'code': 200, 'data': performance})
```

- [ ] **Step 4: 创建 API 路由测试 tests/test_routes.py**

```python
import pytest
from app import create_app
from app.extensions import db
from app.models import Role, User

@pytest.fixture
def app():
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.app_context():
        db.create_all()
        role = Role(name='系统管理员', permissions=['admin', 'user.create', 'user.read'])
        db.session.add(role)
        db.session.commit()
        yield app
        db.drop_all()

def test_login_success(app):
    with app.app_context():
        user = User(username='admin', full_name='酆都大帝', role_id=1)
        user.set_password('admin123')
        db.session.add(user)
        db.session.commit()

    client = app.test_client()
    response = client.post('/api/auth/login', json={
        'username': 'admin',
        'password': 'admin123'
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data['code'] == 200
    assert data['data']['username'] == 'admin'

def test_login_failure(app):
    client = app.test_client()
    response = client.post('/api/auth/login', json={
        'username': 'admin',
        'password': 'wrong'
    })
    assert response.status_code == 401
```

- [ ] **Step 5: 运行测试**

```bash
pytest tests/test_routes.py -v
```

- [ ] **Step 6: 提交代码**

```bash
git add app/routes/auth.py app/routes/users.py tests/test_routes.py
git commit -m "feat: 认证与用户管理 API"
```

---

### Task 5: 亡魂、审判、刑罚、投胎 API

**Files:**
- Create: `地狱火/app/routes/souls.py`
- Create: `地狱火/app/routes/trials.py`
- Create: `地狱火/app/routes/penalties.py`
- Create: `地狱火/app/routes/reincarns.py`

- [ ] **Step 1: 创建亡魂路由 app/routes/souls.py**

```python
from flask import Blueprint, request, jsonify
from app.services import SoulService
from app.utils.decorators import permission_required
from flask_login import login_required

bp = Blueprint('souls', __name__, url_prefix='/api/souls')

@bp.route('', methods=['GET'])
@login_required
def list_souls():
    filters = {
        'status': request.args.get('status'),
        'current_step': request.args.get('current_step'),
        'name': request.args.get('name')
    }
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    result = SoulService.get_souls({k: v for k, v in filters.items() if v}, page, per_page)
    return jsonify({
        'code': 200,
        'data': {
            'items': [s.to_dict() for s in result['items']],
            'total': result['total'],
            'pages': result['pages'],
            'current_page': result['current_page']
        }
    })

@bp.route('/<int:soul_id>', methods=['GET'])
@login_required
def get_soul(soul_id):
    soul = SoulService.get_soul(soul_id)
    if not soul:
        return jsonify({'code': 404, 'message': '亡魂不存在'}), 404
    return jsonify({'code': 200, 'data': soul.to_dict()})

@bp.route('', methods=['POST'])
@login_required
@permission_required('soul.create')
def create_soul():
    data = request.get_json()
    soul = SoulService.create_soul(data, current_user.id)
    return jsonify({'code': 201, 'data': {'id': soul.id, 'name': soul.name}}), 201

@bp.route('/<int:soul_id>', methods=['PUT'])
@login_required
@permission_required('soul.update')
def update_soul(soul_id):
    data = request.get_json()
    soul = SoulService.update_soul(soul_id, data)
    if not soul:
        return jsonify({'code': 404, 'message': '亡魂不存在'}), 404
    return jsonify({'code': 200, 'message': '更新成功'})

@bp.route('/<int:soul_id>', methods=['DELETE'])
@login_required
@permission_required('soul.delete')
def delete_soul(soul_id):
    success = SoulService.delete_soul(soul_id)
    if not success:
        return jsonify({'code': 404, 'message': '亡魂不存在'}), 404
    return jsonify({'code': 200, 'message': '删除成功'})

@bp.route('/<int:soul_id>/advance', methods=['POST'])
@login_required
def advance_soul(soul_id):
    soul = SoulService.advance_soul_step(soul_id)
    if not soul:
        return jsonify({'code': 404, 'message': '亡魂不存在'}), 404
    return jsonify({'code': 200, 'data': {'current_step': soul.current_step}})

# 在 Soul 模型中添加 to_dict 方法
```

- [ ] **Step 2: 创建审判路由 app/routes/trials.py**

```python
from flask import Blueprint, request, jsonify
from app.services import TrialService
from app.utils.decorators import permission_required
from flask_login import login_required

bp = Blueprint('trials', __name__, url_prefix='/api/trials')

@bp.route('', methods=['GET'])
@login_required
def list_trials():
    filters = {
        'soul_id': request.args.get('soul_id', type=int),
        'trial_type': request.args.get('trial_type'),
        'status': request.args.get('status'),
        'judge_id': request.args.get('judge_id', type=int)
    }
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    result = TrialService.get_trials({k: v for k, v in filters.items() if v}, page, per_page)
    return jsonify({
        'code': 200,
        'data': {
            'items': [{'id': t.id, 'soul_id': t.soul_id, 'trial_type': t.trial_type,
                      'verdict': t.verdict, 'status': t.status} for t in result['items']],
            'total': result['total']
        }
    })

@bp.route('/<int:trial_id>', methods=['GET'])
@login_required
def get_trial(trial_id):
    trial = TrialService.get_trial(trial_id)
    if not trial:
        return jsonify({'code': 404, 'message': '审判不存在'}), 404
    return jsonify({'code': 200, 'data': {'id': trial.id, 'verdict': trial.verdict}})

@bp.route('', methods=['POST'])
@login_required
@permission_required('trial.create')
def create_trial():
    data = request.get_json()
    trial = TrialService.create_trial(data['soul_id'], data, current_user.id)
    return jsonify({'code': 201, 'data': {'id': trial.id}}), 201

@bp.route('/<int:trial_id>/verdict', methods=['POST'])
@login_required
@permission_required('trial.update')
def submit_verdict(trial_id):
    data = request.get_json()
    trial = TrialService.submit_verdict(trial_id, data['verdict'], data.get('sentence'), data.get('notes'))
    if not trial:
        return jsonify({'code': 404, 'message': '审判不存在'}), 404
    return jsonify({'code': 200, 'message': '判决提交成功'})
```

- [ ] **Step 3: 创建刑罚路由 app/routes/penalties.py**

```python
from flask import Blueprint, request, jsonify
from app.services import PenaltyService
from app.utils.decorators import permission_required
from flask_login import login_required

bp = Blueprint('penalties', __name__, url_prefix='/api/penalties')

@bp.route('', methods=['GET'])
@login_required
def list_penalties():
    filters = {
        'soul_id': request.args.get('soul_id', type=int),
        'status': request.args.get('status'),
        'penalty_type': request.args.get('penalty_type')
    }
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    result = PenaltyService.get_penalties({k: v for k, v in filters.items() if v}, page, per_page)
    return jsonify({'code': 200, 'data': {'items': [], 'total': result['total']}})

@bp.route('', methods=['POST'])
@login_required
@permission_required('penalty.create')
def create_penalty():
    data = request.get_json()
    penalty = PenaltyService.create_penalty(data['soul_id'], data)
    return jsonify({'code': 201, 'data': {'id': penalty.id}}), 201

@bp.route('/<int:penalty_id>/execute', methods=['POST'])
@login_required
@permission_required('penalty.execute')
def execute_penalty(penalty_id):
    penalty = PenaltyService.execute_penalty(penalty_id, current_user.id)
    if not penalty:
        return jsonify({'code': 404, 'message': '刑罚不存在'}), 404
    return jsonify({'code': 200, 'message': '执行开始'})

@bp.route('/<int:penalty_id>/complete', methods=['POST'])
@login_required
@permission_required('penalty.execute')
def complete_penalty(penalty_id):
    data = request.get_json()
    penalty = PenaltyService.complete_penalty(penalty_id, data.get('notes'))
    if not penalty:
        return jsonify({'code': 404, 'message': '刑罚不存在'}), 404
    return jsonify({'code': 200, 'message': '执行完成'})
```

- [ ] **Step 4: 创建投胎路由 app/routes/reincarns.py**

```python
from flask import Blueprint, request, jsonify
from app.services import ReincarnService
from app.utils.decorators import permission_required
from flask_login import login_required

bp = Blueprint('reincarns', __name__, url_prefix='/api/reincarns')

@bp.route('', methods=['GET'])
@login_required
def list_reincarns():
    filters = {
        'soul_id': request.args.get('soul_id', type=int),
        'status': request.args.get('status'),
        'six_realms': request.args.get('six_realms')
    }
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)

    result = ReincarnService.get_reincarns({k: v for k, v in filters.items() if v}, page, per_page)
    return jsonify({'code': 200, 'data': {'items': [], 'total': result['total']}})

@bp.route('', methods=['POST'])
@login_required
@permission_required('reincarn.create')
def create_reincarn():
    data = request.get_json()
    reincarn = ReincarnService.create_reincarn(data['soul_id'], current_user.id)
    return jsonify({'code': 201, 'data': {'id': reincarn.id}}), 201

@bp.route('/<int:reincarn_id>/forget', methods=['POST'])
@login_required
@permission_required('reincarn.execute')
def execute_forget(reincarn_id):
    reincarn = ReincarnService.execute_forget_drink(reincarn_id, current_user.id)
    if not reincarn:
        return jsonify({'code': 404, 'message': '记录不存在'}), 404
    return jsonify({'code': 200, 'message': '消忆完成'})

@bp.route('/<int:reincarn_id>/reincarnate', methods=['POST'])
@login_required
@permission_required('reincarn.execute')
def execute_reincarnate(reincarn_id):
    data = request.get_json()
    reincarn = ReincarnService.execute_reincarnate(
        reincarn_id,
        data['six_realms'],
        data.get('destination'),
        current_user.id
    )
    if not reincarn:
        return jsonify({'code': 404, 'message': '记录不存在'}), 404
    return jsonify({'code': 200, 'message': '投胎完成'})
```

- [ ] **Step 5: 添加 Soul.to_dict 方法到模型并提交**

```bash
git add app/routes/souls.py app/routes/trials.py app/routes/penalties.py app/routes/reincarns.py
git commit -m "feat: 亡魂、审判、刑罚、投胎管理 API"
```

---

### Task 6: 工作台与公告 API

**Files:**
- Create: `地狱火/app/routes/dashboard.py`
- Create: `地狱火/app/routes/announcements.py`

- [ ] **Step 1: 创建工作台路由 app/routes/dashboard.py**

```python
from flask import Blueprint, jsonify
from app.models import Soul, Trial, Penalty, User
from app.extensions import db
from flask_login import login_required
from sqlalchemy import func

bp = Blueprint('dashboard', __name__, url_prefix='/api/dashboard')

@bp.route('/stats', methods=['GET'])
@login_required
def get_stats():
    total_souls = db.session.query(func.count(Soul.id)).scalar()
    pending_souls = db.session.query(func.count(Soul.id)).filter(Soul.status == 'pending').scalar()
    under_trial = db.session.query(func.count(Soul.id)).filter(Soul.status == 'under_trial').scalar()
    under_penalty = db.session.query(func.count(Soul.id)).filter(Soul.status == 'under_penalty').scalar()
    reincarnated = db.session.query(func.count(Soul.id)).filter(Soul.status == 'reincarnated').scalar()

    total_users = db.session.query(func.count(User.id)).scalar()
    total_trials = db.session.query(func.count(Trial.id)).scalar()
    total_penalties = db.session.query(func.count(Penalty.id)).scalar()

    return jsonify({
        'code': 200,
        'data': {
            'souls': {
                'total': total_souls,
                'pending': pending_souls,
                'under_trial': under_trial,
                'under_penalty': under_penalty,
                'reincarnated': reincarnated
            },
            'users': total_users,
            'trials': total_trials,
            'penalties': total_penalties
        }
    })

@bp.route('/pending', methods=['GET'])
@login_required
def get_pending():
    pending_souls = Soul.query.filter(Soul.status.in_(['pending', 'under_trial', 'awaiting_reincarnation'])).limit(10).all()
    return jsonify({
        'code': 200,
        'data': [{
            'id': s.id,
            'name': s.name,
            'current_step': s.current_step,
            'status': s.status
        } for s in pending_souls]
    })
```

- [ ] **Step 2: 创建公告路由 app/routes/announcements.py**

```python
from flask import Blueprint, request, jsonify
from app.models import Announcement
from app.extensions import db
from app.utils.decorators import permission_required
from flask_login import login_required

bp = Blueprint('announcements', __name__, url_prefix='/api/announcements')

@bp.route('', methods=['GET'])
@login_required
def list_announcements():
    announcements = Announcement.query.order_by(Announcement.created_at.desc()).limit(50).all()
    return jsonify({
        'code': 200,
        'data': [{
            'id': a.id,
            'title': a.title,
            'content': a.content,
            'priority': a.priority,
            'created_at': a.created_at.isoformat()
        } for a in announcements]
    })

@bp.route('', methods=['POST'])
@login_required
@permission_required('announcement.create')
def create_announcement():
    data = request.get_json()
    announcement = Announcement(
        title=data['title'],
        content=data['content'],
        priority=data.get('priority', 'normal'),
        target_roles=data.get('target_roles', []),
        created_by=current_user.id
    )
    db.session.add(announcement)
    db.session.commit()
    return jsonify({'code': 201, 'data': {'id': announcement.id}}), 201
```

- [ ] **Step 3: 提交代码**

```bash
git add app/routes/dashboard.py app/routes/announcements.py
git commit -m "feat: 工作台与公告 API"
```

---

## 阶段三：前端开发

### Task 7: 前端基础结构

**Files:**
- Create: `地狱火/app/static/css/style.css`
- Create: `地狱火/app/static/js/api.js`
- Create: `地狱火/app/static/js/app.js`

- [ ] **Step 1: 创建 CSS 样式 app/static/css/style.css**

```css
:root {
    --primary-color: #8b0000;
    --secondary-color: #2c2c2c;
    --accent-color: #ffd700;
    --bg-color: #1a1a2e;
    --text-color: #e0e0e0;
    --border-color: #3d3d5c;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Microsoft YaHei', Arial, sans-serif;
    background-color: var(--bg-color);
    color: var(--text-color);
}

.container {
    display: flex;
    min-height: 100vh;
}

.sidebar {
    width: 250px;
    background-color: var(--secondary-color);
    padding: 20px;
    border-right: 1px solid var(--border-color);
}

.sidebar h1 {
    color: var(--accent-color);
    font-size: 1.5rem;
    margin-bottom: 30px;
    text-align: center;
}

.menu {
    list-style: none;
}

.menu li {
    margin-bottom: 10px;
}

.menu a {
    display: block;
    padding: 12px 15px;
    color: var(--text-color);
    text-decoration: none;
    border-radius: 5px;
    transition: background 0.3s;
}

.menu a:hover, .menu a.active {
    background-color: var(--primary-color);
}

.main-content {
    flex: 1;
    padding: 30px;
    overflow-y: auto;
}

.header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 30px;
    padding-bottom: 20px;
    border-bottom: 1px solid var(--border-color);
}

.card {
    background-color: var(--secondary-color);
    border-radius: 10px;
    padding: 20px;
    margin-bottom: 20px;
    border: 1px solid var(--border-color);
}

.btn {
    padding: 10px 20px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    font-size: 1rem;
}

.btn-primary {
    background-color: var(--primary-color);
    color: white;
}

.btn-secondary {
    background-color: var(--border-color);
    color: var(--text-color);
}

table {
    width: 100%;
    border-collapse: collapse;
}

th, td {
    padding: 12px;
    text-align: left;
    border-bottom: 1px solid var(--border-color);
}

th {
    background-color: var(--bg-color);
    color: var(--accent-color);
}

.login-container {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
}

.login-box {
    width: 400px;
    background-color: var(--secondary-color);
    padding: 40px;
    border-radius: 10px;
    border: 1px solid var(--border-color);
}

.login-box h2 {
    color: var(--accent-color);
    text-align: center;
    margin-bottom: 30px;
}

.form-group {
    margin-bottom: 20px;
}

.form-group label {
    display: block;
    margin-bottom: 8px;
}

.form-group input, .form-group select, .form-group textarea {
    width: 100%;
    padding: 10px;
    border: 1px solid var(--border-color);
    border-radius: 5px;
    background-color: var(--bg-color);
    color: var(--text-color);
}

.stats-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
    margin-bottom: 30px;
}

.stat-card {
    background-color: var(--secondary-color);
    padding: 20px;
    border-radius: 10px;
    text-align: center;
    border: 1px solid var(--border-color);
}

.stat-card h3 {
    color: var(--accent-color);
    font-size: 2rem;
}

.stat-card p {
    color: var(--text-color);
    margin-top: 10px;
}
```

- [ ] **Step 2: 创建 API 客户端 app/static/js/api.js**

```javascript
const API_BASE = '/api';

const api = {
    async request(method, endpoint, data = null) {
        const options = {
            method,
            headers: { 'Content-Type': 'application/json' },
            credentials: 'include'
        };
        if (data) {
            options.body = JSON.stringify(data);
        }
        const response = await fetch(`${API_BASE}${endpoint}`, options);
        const result = await response.json();
        if (!response.ok) {
            throw new Error(result.message || '请求失败');
        }
        return result;
    },

    auth: {
        login: (username, password) => api.request('POST', '/auth/login', { username, password }),
        logout: () => api.request('POST', '/auth/logout'),
        me: () => api.request('GET', '/auth/me')
    },

    souls: {
        list: (params) => api.request('GET', `/souls?${new URLSearchParams(params)}`),
        get: (id) => api.request('GET', `/souls/${id}`),
        create: (data) => api.request('POST', '/souls', data),
        update: (id, data) => api.request('PUT', `/souls/${id}`, data),
        delete: (id) => api.request('DELETE', `/souls/${id}`),
        advance: (id) => api.request('POST', `/souls/${id}/advance`)
    },

    trials: {
        list: (params) => api.request('GET', `/trials?${new URLSearchParams(params)}`),
        create: (data) => api.request('POST', '/trials', data),
        verdict: (id, data) => api.request('POST', `/trials/${id}/verdict`, data)
    },

    penalties: {
        list: (params) => api.request('GET', `/penalties?${new URLSearchParams(params)}`),
        create: (data) => api.request('POST', '/penalties', data),
        execute: (id) => api.request('POST', `/penalties/${id}/execute`),
        complete: (id, notes) => api.request('POST', `/penalties/${id}/complete`, { notes })
    },

    reincarns: {
        list: (params) => api.request('GET', `/reincarns?${new URLSearchParams(params)}`),
        create: (data) => api.request('POST', '/reincarns', data),
        forget: (id) => api.request('POST', `/reincarns/${id}/forget`),
        reincarnate: (id, data) => api.request('POST', `/reincarns/${id}/reincarnate`, data)
    },

    users: {
        list: (params) => api.request('GET', `/users?${new URLSearchParams(params)}`),
        get: (id) => api.request('GET', `/users/${id}`),
        create: (data) => api.request('POST', '/users', data),
        update: (id, data) => api.request('PUT', `/users/${id}`, data),
        delete: (id) => api.request('DELETE', `/users/${id}`)
    },

    dashboard: {
        stats: () => api.request('GET', '/dashboard/stats'),
        pending: () => api.request('GET', '/dashboard/pending')
    }
};
```

- [ ] **Step 3: 创建主应用逻辑 app/static/js/app.js**

```javascript
class App {
    constructor() {
        this.currentUser = null;
        this.pages = {};
    }

    async init() {
        await this.checkAuth();
        this.setupNavigation();
    }

    async checkAuth() {
        try {
            const result = await api.auth.me();
            this.currentUser = result.data;
            this.showMainApp();
        } catch (e) {
            this.showLogin();
        }
    }

    showLogin() {
        document.getElementById('app').innerHTML = `
            <div class="login-container">
                <div class="login-box">
                    <h2>地府管理系统</h2>
                    <form id="login-form">
                        <div class="form-group">
                            <label>用户名</label>
                            <input type="text" name="username" required>
                        </div>
                        <div class="form-group">
                            <label>密码</label>
                            <input type="password" name="password" required>
                        </div>
                        <button type="submit" class="btn btn-primary" style="width:100%">登录</button>
                    </form>
                </div>
            </div>
        `;
        document.getElementById('login-form').addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(e.target);
            try {
                await api.auth.login(formData.get('username'), formData.get('password'));
                window.location.reload();
            } catch (err) {
                alert(err.message);
            }
        });
    }

    showMainApp() {
        document.getElementById('app').innerHTML = `
            <div class="container">
                <div class="sidebar">
                    <h1>🏛️ 地府管理</h1>
                    <ul class="menu">
                        <li><a href="#" data-page="dashboard" class="active">工作台</a></li>
                        <li><a href="#" data-page="souls">亡魂管理</a></li>
                        <li><a href="#" data-page="trials">审判管理</a></li>
                        <li><a href="#" data-page="penalties">刑罚执行</a></li>
                        <li><a href="#" data-page="reincarns">投胎管理</a></li>
                        <li><a href="#" data-page="users">人员管理</a></li>
                        <li><a href="#" data-page="announcements">公告</a></li>
                    </ul>
                </div>
                <div class="main-content">
                    <div class="header">
                        <h2 id="page-title">工作台</h2>
                        <div>
                            <span>${this.currentUser.full_name} (${this.currentUser.role})</span>
                            <button class="btn btn-secondary" onclick="app.logout()">退出</button>
                        </div>
                    </div>
                    <div id="page-content"></div>
                </div>
            </div>
        `;
        this.loadPage('dashboard');
    }

    setupNavigation() {
        document.addEventListener('click', (e) => {
            if (e.target.matches('[data-page]')) {
                e.preventDefault();
                const page = e.target.dataset.page;
                document.querySelectorAll('.menu a').forEach(a => a.classList.remove('active'));
                e.target.classList.add('active');
                this.loadPage(page);
            }
        });
    }

    async loadPage(page) {
        const titles = {
            dashboard: '工作台', souls: '亡魂管理', trials: '审判管理',
            penalties: '刑罚执行', reincarns: '投胎管理', users: '人员管理', announcements: '公告'
        };
        document.getElementById('page-title').textContent = titles[page] || page;
        if (this.pages[page]) {
            document.getElementById('page-content').innerHTML = this.pages[page]();
        }
    }

    async logout() {
        await api.auth.logout();
        window.location.reload();
    }
}

const app = new App();
document.addEventListener('DOMContentLoaded', () => app.init());
```

- [ ] **Step 4: 提交代码**

```bash
git add app/static/css/style.css app/static/js/api.js app/static/js/app.js
git commit -m "feat: 前端基础结构 - CSS, API客户端, 主应用"
```

---

### Task 8: 核心页面开发

**Files:**
- Create: `地狱火/app/static/index.html`
- Create: `地狱火/app/static/js/dashboard.js`
- Create: `地狱火/app/static/js/souls.js`
- Create: `地狱火/app/static/js/users.js`

- [ ] **Step 1: 创建主页面 app/static/index.html**

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>地府管理系统</title>
    <link rel="stylesheet" href="/static/css/style.css">
</head>
<body>
    <div id="app"></div>
    <script src="/static/js/api.js"></script>
    <script src="/static/js/app.js"></script>
    <script src="/static/js/dashboard.js"></script>
    <script src="/static/js/souls.js"></script>
    <script src="/static/js/users.js"></script>
</body>
</html>
```

- [ ] **Step 2: 创建工作台页面 app/static/js/dashboard.js**

```javascript
app.pages['dashboard'] = function() {
    return `
        <div class="stats-grid">
            <div class="stat-card">
                <h3 id="stat-total">0</h3>
                <p>亡魂总数</p>
            </div>
            <div class="stat-card">
                <h3 id="stat-pending">0</h3>
                <p>待处理</p>
            </div>
            <div class="stat-card">
                <h3 id="stat-trial">0</h3>
                <p>审理中</p>
            </div>
            <div class="stat-card">
                <h3 id="stat-reincarnated">0</h3>
                <p>已投胎</p>
            </div>
        </div>
        <div class="card">
            <h3>待办任务</h3>
            <div id="pending-list" style="margin-top:15px"></div>
        </div>
    `;
};

app.loadPage = async function(page) {
    const titles = {
        dashboard: '工作台', souls: '亡魂管理', trials: '审判管理',
        penalties: '刑罚执行', reincarns: '投胎管理', users: '人员管理', announcements: '公告'
    };
    document.getElementById('page-title').textContent = titles[page] || page;
    document.getElementById('page-content').innerHTML = this.pages[page]();

    if (page === 'dashboard') {
        this.loadDashboard();
    }
};

app.loadDashboard = async function() {
    try {
        const stats = await api.dashboard.stats();
        const data = stats.data;
        document.getElementById('stat-total').textContent = data.souls.total;
        document.getElementById('stat-pending').textContent = data.souls.pending;
        document.getElementById('stat-trial').textContent = data.souls.under_trial;
        document.getElementById('stat-reincarnated').textContent = data.souls.reincarnated;

        const pending = await api.dashboard.pending();
        const list = document.getElementById('pending-list');
        if (pending.data.length === 0) {
            list.innerHTML = '<p>暂无待办任务</p>';
        } else {
            list.innerHTML = '<table><thead><tr><th>ID</th><th>姓名</th><th>当前步骤</th><th>状态</th></tr></thead><tbody>' +
                pending.data.map(s => `<tr><td>${s.id}</td><td>${s.name}</td><td>${s.current_step}</td><td>${s.status}</td></tr>`).join('') +
                '</tbody></table>';
        }
    } catch (e) {
        console.error('加载工作台失败:', e);
    }
};
```

- [ ] **Step 3: 创建亡魂管理页面 app/static/js/souls.js**

```javascript
app.pages['souls'] = function() {
    return `
        <div class="card">
            <div style="display:flex;justify-content:space-between;margin-bottom:20px">
                <input type="text" id="soul-search" placeholder="搜索亡魂姓名" style="padding:8px;width:300px">
                <button class="btn btn-primary" onclick="app.showSoulForm()">新增亡魂</button>
            </div>
            <div id="soul-form" style="display:none;margin-bottom:20px;padding:20px;background:var(--bg-color);border-radius:5px">
                <h3>新增亡魂</h3>
                <form id="soul-form-inner" onsubmit="app.submitSoulForm(event)">
                    <div style="display:grid;grid-template-columns:1fr 1fr;gap:15px">
                        <div class="form-group">
                            <label>姓名</label>
                            <input type="text" name="name" required>
                        </div>
                        <div class="form-group">
                            <label>死亡时间</label>
                            <input type="datetime-local" name="death_time" required>
                        </div>
                        <div class="form-group">
                            <label>死因</label>
                            <input type="text" name="death_cause">
                        </div>
                        <div class="form-group">
                            <label>籍贯</label>
                            <input type="text" name="hometown">
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary" style="margin-top:15px">保存</button>
                    <button type="button" class="btn btn-secondary" onclick="app.hideSoulForm()">取消</button>
                </form>
            </div>
            <div id="soul-list"></div>
        </div>
    `;
};

app.showSoulForm = function() {
    document.getElementById('soul-form').style.display = 'block';
};

app.hideSoulForm = function() {
    document.getElementById('soul-form').style.display = 'none';
    document.getElementById('soul-form-inner').reset();
};

app.submitSoulForm = async function(e) {
    e.preventDefault();
    const formData = new FormData(e.target);
    const data = {
        name: formData.get('name'),
        death_time: formData.get('death_time').replace('T', ' ') + ':00',
        death_cause: formData.get('death_cause'),
        hometown: formData.get('hometown')
    };
    try {
        await api.souls.create(data);
        alert('创建成功');
        this.hideSoulForm();
        this.loadPage('souls');
    } catch (err) {
        alert(err.message);
    }
};

const originalLoadPage = app.loadPage;
app.loadPage = async function(page) {
    const titles = {
        dashboard: '工作台', souls: '亡魂管理', trials: '审判管理',
        penalties: '刑罚执行', reincarns: '投胎管理', users: '人员管理', announcements: '公告'
    };
    document.getElementById('page-title').textContent = titles[page] || page;
    document.getElementById('page-content').innerHTML = this.pages[page]();

    if (page === 'dashboard') {
        this.loadDashboard();
    } else if (page === 'souls') {
        this.loadSouls();
    }
};

app.loadSouls = async function() {
    try {
        const result = await api.souls.list({});
        const list = document.getElementById('soul-list');
        if (result.data.items.length === 0) {
            list.innerHTML = '<p>暂无亡魂记录</p>';
        } else {
            list.innerHTML = '<table><thead><tr><th>ID</th><th>姓名</th><th>死亡时间</th><th>死因</th><th>当前步骤</th><th>状态</th><th>操作</th></tr></thead><tbody>' +
                result.data.items.map(s => `
                    <tr>
                        <td>${s.id}</td>
                        <td>${s.name}</td>
                        <td>${s.death_time}</td>
                        <td>${s.death_cause || '-'}</td>
                        <td>${s.current_step}</td>
                        <td>${s.status}</td>
                        <td>
                            <button class="btn btn-secondary" onclick="app.advanceSoul(${s.id})">推进流程</button>
                        </td>
                    </tr>
                `).join('') + '</tbody></table>';
        }
    } catch (e) {
        console.error('加载亡魂列表失败:', e);
    }
};

app.advanceSoul = async function(id) {
    try {
        await api.souls.advance(id);
        alert('流程已推进');
        this.loadSouls();
    } catch (e) {
        alert(e.message);
    }
};
```

- [ ] **Step 4: 创建用户管理页面 app/static/js/users.js**

```javascript
app.pages['users'] = function() {
    return `
        <div class="card">
            <div style="display:flex;justify-content:space-between;margin-bottom:20px">
                <input type="text" id="user-search" placeholder="搜索用户名" style="padding:8px;width:300px">
                <button class="btn btn-primary" onclick="app.showUserForm()">新增用户</button>
            </div>
            <div id="user-form" style="display:none;margin-bottom:20px;padding:20px;background:var(--bg-color);border-radius:5px">
                <h3>新增用户</h3>
                <form id="user-form-inner" onsubmit="app.submitUserForm(event)">
                    <div style="display:grid;grid-template-columns:1fr 1fr;gap:15px">
                        <div class="form-group">
                            <label>用户名</label>
                            <input type="text" name="username" required>
                        </div>
                        <div class="form-group">
                            <label>姓名</label>
                            <input type="text" name="full_name" required>
                        </div>
                        <div class="form-group">
                            <label>密码</label>
                            <input type="password" name="password" required>
                        </div>
                        <div class="form-group">
                            <label>角色</label>
                            <select name="role_id" required>
                                <option value="">请选择角色</option>
                            </select>
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary" style="margin-top:15px">保存</button>
                    <button type="button" class="btn btn-secondary" onclick="app.hideUserForm()">取消</button>
                </form>
            </div>
            <div id="user-list"></div>
        </div>
    `;
};

app.showUserForm = function() {
    document.getElementById('user-form').style.display = 'block';
};

app.hideUserForm = function() {
    document.getElementById('user-form').style.display = 'none';
    document.getElementById('user-form-inner').reset();
};

app.submitUserForm = async function(e) {
    e.preventDefault();
    const formData = new FormData(e.target);
    const data = {
        username: formData.get('username'),
        full_name: formData.get('full_name'),
        password: formData.get('password'),
        role_id: parseInt(formData.get('role_id'))
    };
    try {
        await api.users.create(data);
        alert('创建成功');
        this.hideUserForm();
        this.loadPage('users');
    } catch (err) {
        alert(err.message);
    }
};
```

- [ ] **Step 5: 添加用户列表加载逻辑**

```javascript
const originalLoadPageUsers = app.loadPage;
app.loadPage = async function(page) {
    const titles = {
        dashboard: '工作台', souls: '亡魂管理', trials: '审判管理',
        penalties: '刑罚执行', reincarns: '投胎管理', users: '人员管理', announcements: '公告'
    };
    document.getElementById('page-title').textContent = titles[page] || page;
    document.getElementById('page-content').innerHTML = this.pages[page]();

    if (page === 'dashboard') {
        this.loadDashboard();
    } else if (page === 'souls') {
        this.loadSouls();
    } else if (page === 'users') {
        this.loadUsers();
    }
};

app.loadUsers = async function() {
    try {
        const result = await api.users.list({});
        const list = document.getElementById('user-list');
        if (result.data.items.length === 0) {
            list.innerHTML = '<p>暂无用户</p>';
        } else {
            list.innerHTML = '<table><thead><tr><th>ID</th><th>用户名</th><th>姓名</th><th>角色</th><th>状态</th><th>创建时间</th></tr></thead><tbody>' +
                result.data.items.map(u => `<tr><td>${u.id}</td><td>${u.username}</td><td>${u.full_name}</td><td>${u.role || '-'}</td><td>${u.status}</td><td>${u.created_at}</td></tr>`).join('') +
                '</tbody></table>';
        }
    } catch (e) {
        console.error('加载用户列表失败:', e);
    }
};
```

- [ ] **Step 6: 提交代码**

```bash
git add app/static/index.html app/static/js/dashboard.js app/static/js/souls.js app/static/js/users.js
git commit -m "feat: 前端核心页面 - 工作台、亡魂管理、人员管理"
```

---

## 阶段四：测试

### Task 9: Playwright E2E 测试

**Files:**
- Create: `地狱火/tests/e2e/conftest.py`
- Create: `地狱火/tests/e2e/test_login.py`
- Create: `地狱火/tests/e2e/test_soul_flow.py`
- Create: `地狱火/tests/e2e/test_admin.py`

- [ ] **Step 1: 创建 Playwright 配置 tests/e2e/conftest.py**

```python
import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope='session')
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture
def app_url():
    return 'http://localhost:5000'
```

- [ ] **Step 2: 创建登录测试 tests/e2e/test_login.py**

```python
import pytest

def test_login_success(page, app_url):
    """测试成功登录"""
    page.goto(f'{app_url}/')
    page.wait_for_selector('#login-form')

    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'admin123')
    page.click('button[type="submit"]')

    page.wait_for_selector('.sidebar', timeout=5000)
    assert '地府管理' in page.content()

def test_login_failure(page, app_url):
    """测试登录失败"""
    page.goto(f'{app_url}/')
    page.wait_for_selector('#login-form')

    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'wrong')
    page.click('button[type="submit"]')

    page.wait_for_selector('text=用户名或密码错误', timeout=5000)
```

- [ ] **Step 3: 创建亡魂全流程测试 tests/e2e/test_soul_flow.py**

```python
import pytest

def test_soul_full_flow(page, app_url):
    """测试亡魂从勾魂到投胎的完整流程"""
    # 1. 登录
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'admin123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    # 2. 创建新亡魂
    page.click('a[data-page="souls"]')
    page.wait_for_selector('#soul-form')
    page.click('button:has-text("新增亡魂")')

    page.fill('input[name="name"]', '测试亡魂')
    page.fill('input[name="death_time"]', '2026-05-01T12:00')
    page.fill('input[name="death_cause"]', '测试死因')
    page.fill('input[name="hometown"]', '测试籍贯')
    page.click('button:has-text("保存")')

    # 3. 验证亡魂创建成功
    page.wait_for_selector('table')
    assert '测试亡魂' in page.content()

    # 4. 推进流程
    page.click('button:has-text("推进流程")')
    page.wait_for_selector('text=流程已推进')

    # 5. 验证状态更新
    page.reload()
    page.wait_for_selector('table')
    assert 'registered' in page.content()

def test_soul_list_pagination(page, app_url):
    """测试亡魂列表分页"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'admin123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="souls"]')
    page.wait_for_selector('#soul-list')
    assert page.is_visible('#soul-list')
```

- [ ] **Step 4: 创建管理员功能测试 tests/e2e/test_admin.py**

```python
import pytest

def test_dashboard_stats(page, app_url):
    """测试工作台统计数据"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'admin123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.wait_for_selector('.stats-grid')
    assert page.is_visible('#stat-total')

def test_user_list(page, app_url):
    """测试用户列表"""
    page.goto(f'{app_url}/')
    page.fill('input[name="username"]', 'admin')
    page.fill('input[name="password"]', 'admin123')
    page.click('button[type="submit"]')
    page.wait_for_selector('.sidebar', timeout=5000)

    page.click('a[data-page="users"]')
    page.wait_for_selector('#user-list')
    assert page.is_visible('#user-list')
```

- [ ] **Step 5: 更新路由以支持页面渲染**

```python
# 在 app/__init__.py 添加页面路由
from flask import send_file

@bp.route('/')
def index():
    return send_file('../static/index.html')
```

- [ ] **Step 6: 提交测试代码**

```bash
git add tests/e2e/
git commit -m "test: Playwright E2E 测试 - 登录、亡魂流程、管理员功能"
```

---

## 阶段五：数据初始化

### Task 10: 数据库初始化与默认数据

**Files:**
- Modify: `地狱火/init_db.py`

- [ ] **Step 1: 更新 init_db.py 添加预置数据**

```python
from app import create_app
from app.extensions import db
from app.models import Role, User, Soul
from datetime import datetime, timedelta

def init_database():
    app = create_app()
    with app.app_context():
        # 创建所有表
        db.create_all()

        # 检查是否已有数据
        if Role.query.first() is not None:
            print("数据库已有数据，跳过初始化")
            return

        # 创建角色
        roles_data = [
            {"name": "酆都大帝", "permissions": ["admin"], "region_scope": "all", "level": 1},
            {"name": "东方鬼帝", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "east", "level": 2},
            {"name": "南方鬼帝", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "south", "level": 2},
            {"name": "西方鬼帝", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "west", "level": 2},
            {"name": "北方鬼帝", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "north", "level": 2},
            {"name": "中央鬼帝", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "center", "level": 2},
            {"name": "秦广王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_1", "level": 3},
            {"name": "楚江王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_2", "level": 3},
            {"name": "宋帝王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_3", "level": 3},
            {"name": "五官王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_4", "level": 3},
            {"name": "阎罗王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_5", "level": 3},
            {"name": "卞城王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_6", "level": 3},
            {"name": "泰山王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_7", "level": 3},
            {"name": "都市王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_8", "level": 3},
            {"name": "平等王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_9", "level": 3},
            {"name": "转轮王", "permissions": ["soul.read", "reincarn.create", "reincarn.execute"], "region_scope": "hall_10", "level": 3},
            {"name": "判官", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_*", "level": 4},
            {"name": "黑白无常", "permissions": ["soul.create", "soul.read"], "region_scope": "all", "level": 5},
            {"name": "牛头马面", "permissions": ["soul.read", "penalty.execute"], "region_scope": "all", "level": 5},
            {"name": "孟婆", "permissions": ["soul.read", "reincarn.execute"], "region_scope": "all", "level": 5},
            {"name": "鬼卒/夜叉", "permissions": ["soul.create", "soul.read", "penalty.execute"], "region_scope": "local", "level": 6},
            {"name": "典籍官", "permissions": ["soul.read", "soul.update", "soul.delete", "trial.read"], "region_scope": "all", "level": 4},
            {"name": "日夜游神", "permissions": ["soul.read"], "region_scope": "all", "level": 5},
            {"name": "城隍", "permissions": ["soul.create", "soul.read"], "region_scope": "city", "level": 4},
            {"name": "土地神", "permissions": ["soul.create", "soul.read"], "region_scope": "village", "level": 5},
            {"name": "钟馗", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "all", "level": 4},
            {"name": "系统管理员", "permissions": ["admin"], "region_scope": "system", "level": 0},
        ]

        role_map = {}
        for r in roles_data:
            role = Role(name=r["name"], permissions=r["permissions"], region_scope=r["region_scope"])
            db.session.add(role)
            db.session.flush()
            role_map[r["name"]] = role.id

        # 创建默认用户
        users_data = [
            {"username": "admin", "full_name": "酆都大帝", "role": "酆都大帝"},
            {"username": "baiwuchang", "full_name": "白无常", "role": "黑白无常"},
            {"username": "heiwuchang", "full_name": "黑无常", "role": "黑白无常"},
            {"username": "mengpo", "full_name": "孟婆", "role": "孟婆"},
            {"username": "zhongkui", "full_name": "钟馗", "role": "钟馗"},
            {"username": "niutou", "full_name": "牛头", "role": "牛头马面"},
            {"username": "mamian", "full_name": "马面", "role": "牛头马面"},
            {"username": "judge001", "full_name": "首席判官", "role": "判官"},
            {"username": "qinguang", "full_name": "秦广王", "role": "秦广王"},
            {"username": "zhuanlun", "full_name": "转轮王", "role": "转轮王"},
        ]

        for u in users_data:
            user = User(
                username=u["username"],
                full_name=u["full_name"],
                role_id=role_map[u["role"]]
            )
            user.set_password("password123")
            db.session.add(user)

        # 创建一些测试亡魂
        souls_data = [
            {"name": "张三", "death_time": datetime.now() - timedelta(days=5), "death_cause": "病故", "hometown": "南京", "current_step": "captured"},
            {"name": "李四", "death_time": datetime.now() - timedelta(days=3), "death_cause": "意外", "hometown": "北京", "current_step": "registered"},
            {"name": "王五", "death_time": datetime.now() - timedelta(days=1), "death_cause": "老逝", "hometown": "上海", "current_step": "pre_trial"},
        ]

        for s in souls_data:
            soul = Soul(**s)
            db.session.add(soul)

        db.session.commit()
        print("数据库初始化完成!")
        print(f"已创建 {len(roles_data)} 个角色")
        print(f"已创建 {len(users_data)} 个用户")
        print(f"默认密码: password123")

if __name__ == '__main__':
    init_database()
```

- [ ] **Step 2: 提交代码**

```bash
git add init_db.py
git commit -m "feat: 数据库初始化脚本 - 预置角色、用户、测试数据"
```

---

## 实施总结

| 阶段 | 任务 | 产出 |
|------|------|------|
| 一 | 项目基础设施 | Flask 应用结构 |
| 一 | 数据模型 | 7 个数据模型 + 测试 |
| 一 | 服务层 | 6 个服务类 + 测试 |
| 二 | 后端 API | 认证、用户、亡魂、审判、刑罚、投胎、看板 API |
| 三 | 前端开发 | HTML + CSS + JS 完整 SPA |
| 四 | E2E 测试 | Playwright 测试用例 |
| 五 | 数据初始化 | 27 个角色 + 10 个默认用户 |

---

## 计划执行方式

**计划已保存至 `docs/superpowers/plans/2026-05-10-underworld-management-system-plan.md`**

**执行选项：**

**1. Subagent-Driven (推荐)** — 我将启动多个并行的开发 agent，每个负责一个任务（后端、前端、测试），任务完成后进行代码审查

**2. Inline Execution** — 在当前会话中顺序执行任务，带检查点

你选择哪种方式？
