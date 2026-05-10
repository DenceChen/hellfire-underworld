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
        return {
            'user_id': user_id,
            'username': user.username,
            'full_name': user.full_name,
            'role': user.role.name if user.role else None
        }
