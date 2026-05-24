import pytest
from datetime import datetime, timedelta
from app import create_app
from app.extensions import db
from app.services import SoulService, AuthService, AuditService
from app.models import Role, User, Soul, Trial, AuditLog


class TestConfig:
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    SECRET_KEY = 'test-secret-key'
    BCRYPT_LOG_ROUNDS = 4
    WTF_CSRF_ENABLED = False


@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()

        # 创建角色和用户
        role = Role(name='酆都大帝', permissions=['admin'], region_scope='all')
        db.session.add(role)
        db.session.commit()

        user = User(username='admin', full_name='酆都大帝', role_id=role.id)
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()

        yield app
        db.drop_all()


def test_audit_log_records_soul_creation(app):
    """亡魂创建时应记录审计日志"""
    with app.app_context():
        user = User.query.first()
        role = Role.query.first()

        # 创建亡魂
        data = {
            'name': '张三',
            'death_time': '2026-05-01 12:00:00',
            'death_cause': '病故',
            'hometown': '南京'
        }
        soul = SoulService.create_soul(data, user.id)

        # 验证审计日志已记录
        logs = AuditLog.query.filter_by(object_type='soul', object_id=soul.id, action='created').all()
        assert len(logs) >= 1
        log = logs[0]
        assert log.actor_id == user.id
        assert log.object_type == 'soul'
        assert log.new_value is not None


def test_audit_log_records_soul_status_change(app):
    """亡魂状态变更时应记录详情"""
    with app.app_context():
        user = User.query.first()

        # 创建亡魂
        soul = Soul(name='李四', death_time=datetime(2026, 5, 1, 12, 0, 0),
                    death_cause='意外', current_step='captured', status='pending')
        db.session.add(soul)
        db.session.commit()
        soul_id = soul.id

        # 记录状态变更
        AuditService.record_action(
            action='status_changed',
            actor_id=user.id,
            object_type='soul',
            object_id=soul_id,
            old_value={'status': 'pending', 'current_step': 'captured'},
            new_value={'status': 'under_trial', 'current_step': 'pre_trial'}
        )

        # 验证日志
        logs = AuditLog.query.filter_by(object_type='soul', object_id=soul_id, action='status_changed').all()
        assert len(logs) == 1
        log = logs[0]
        assert log.old_value is not None
        assert log.new_value is not None


def test_audit_log_records_trial_verdict(app):
    """审判判决时应记录"""
    with app.app_context():
        user = User.query.first()

        # 创建亡魂和审判记录
        soul = Soul(name='王五', death_time=datetime(2026, 5, 1, 12, 0, 0),
                    current_step='pre_trial', status='under_trial')
        db.session.add(soul)
        db.session.commit()

        trial = Trial(
            soul_id=soul.id,
            trial_type='final_trial',
            judge_id=user.id,
            verdict='minor_sin',
            sentence='有期徒刑一年',
            status='completed'
        )
        db.session.add(trial)
        db.session.commit()

        # 记录判决
        AuditService.record_action(
            action='created',
            actor_id=user.id,
            object_type='trial',
            object_id=trial.id,
            new_value={'verdict': 'minor_sin', 'sentence': '有期徒刑一年'}
        )

        # 验证日志
        logs = AuditLog.query.filter_by(object_type='trial', object_id=trial.id).all()
        assert len(logs) >= 1
        log = logs[0]
        assert log.action == 'created'
        assert log.actor_id == user.id


def test_audit_log_records_user_login(app):
    """用户登录时应记录"""
    with app.app_context():
        user = User.query.first()

        # 记录登录
        AuditService.record_action(
            action='login',
            actor_id=user.id,
            object_type='user',
            object_id=user.id,
            ip_address='127.0.0.1'
        )

        # 验证日志
        logs = AuditLog.query.filter_by(action='login', actor_id=user.id).all()
        assert len(logs) >= 1
        log = logs[0]
        assert log.ip_address == '127.0.0.1'


def test_audit_log_filters_by_actor(app):
    """支持按用户ID过滤"""
    with app.app_context():
        user1 = User(username='user1', full_name='用户一', role_id=1)
        user1.set_password('pass')
        user2 = User(username='user2', full_name='用户二', role_id=1)
        user2.set_password('pass')
        db.session.add_all([user1, user2])
        db.session.commit()

        # 两人分别产生操作
        AuditService.record_action('created', user1.id, 'soul', 1)
        AuditService.record_action('created', user1.id, 'soul', 2)
        AuditService.record_action('created', user2.id, 'soul', 3)

        # 按 user1 过滤
        result = AuditService.query_logs(filters={'actor_id': user1.id})
        assert result['total'] == 2

        # 按 user2 过滤
        result = AuditService.query_logs(filters={'actor_id': user2.id})
        assert result['total'] == 1


def test_audit_log_filters_by_date_range(app):
    """支持按日期范围过滤"""
    with app.app_context():
        user = User.query.first()

        now = datetime.utcnow()
        yesterday = now - timedelta(days=1)
        two_days_ago = now - timedelta(days=2)

        # 手动创建不同时间的日志
        log1 = AuditLog(action='created', actor_id=user.id, object_type='soul', object_id=1,
                        timestamp=two_days_ago)
        log2 = AuditLog(action='created', actor_id=user.id, object_type='soul', object_id=2,
                        timestamp=yesterday)
        log3 = AuditLog(action='created', actor_id=user.id, object_type='soul', object_id=3,
                        timestamp=now)
        db.session.add_all([log1, log2, log3])
        db.session.commit()

        # 按日期范围过滤（昨天到今天）
        result = AuditService.query_logs(filters={
            'start_date': yesterday.replace(hour=0, minute=0, second=0),
            'end_date': now
        })
        assert result['total'] == 2


def test_audit_log_filters_by_object_type(app):
    """支持按对象类型过滤"""
    with app.app_context():
        user = User.query.first()

        AuditService.record_action('created', user.id, 'soul', 1)
        AuditService.record_action('created', user.id, 'soul', 2)
        AuditService.record_action('created', user.id, 'trial', 1)
        AuditService.record_action('created', user.id, 'penalty', 1)

        # 只看 soul 类型
        result = AuditService.query_logs(filters={'object_type': 'soul'})
        assert result['total'] == 2

        # 只看 trial 类型
        result = AuditService.query_logs(filters={'object_type': 'trial'})
        assert result['total'] == 1


def test_audit_log_pagination(app):
    """分页功能正常"""
    with app.app_context():
        user = User.query.first()

        # 创建 25 条日志
        for i in range(25):
            AuditService.record_action('created', user.id, 'soul', i + 1)

        # 默认每页 20 条
        result = AuditService.query_logs()
        assert result['total'] == 25
        assert len(result['items']) == 20
        assert result['pages'] == 2

        # 第二页
        result = AuditService.query_logs(page=2)
        assert len(result['items']) == 5


def test_audit_log_get_log(app):
    """获取单条日志"""
    with app.app_context():
        user = User.query.first()

        log = AuditService.record_action('created', user.id, 'soul', 99)

        retrieved = AuditService.get_log(log.id)
        assert retrieved is not None
        assert retrieved.id == log.id
        assert retrieved.action == 'created'


def test_audit_log_stats(app):
    """统计数据正确"""
    with app.app_context():
        user = User.query.first()

        AuditService.record_action('created', user.id, 'soul', 1)
        AuditService.record_action('updated', user.id, 'soul', 1)
        AuditService.record_action('status_changed', user.id, 'soul', 1)
        AuditService.record_action('created', user.id, 'trial', 1)

        stats = AuditService.get_stats()
        assert stats['total'] == 4
        assert stats['by_action']['created'] == 2
        assert stats['by_action']['updated'] == 1
        assert stats['by_action']['status_changed'] == 1
        assert stats['by_object_type']['soul'] == 3
        assert stats['by_object_type']['trial'] == 1