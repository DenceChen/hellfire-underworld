from app import create_app
from app.extensions import db
from app.models import Role, User, Soul
from datetime import datetime, timedelta

def init_database():
    app = create_app()
    with app.app_context():
        db.create_all()

        if Role.query.first() is not None:
            print("数据库已有数据，跳过初始化")
            return

        roles_data = [
            {"name": "酆都大帝", "permissions": ["admin"], "region_scope": "all"},
            {"name": "东方鬼帝", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "east"},
            {"name": "南方鬼帝", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "south"},
            {"name": "西方鬼帝", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "west"},
            {"name": "北方鬼帝", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "north"},
            {"name": "中央鬼帝", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "center"},
            {"name": "秦广王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_1"},
            {"name": "楚江王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_2"},
            {"name": "宋帝王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_3"},
            {"name": "五官王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_4"},
            {"name": "阎罗王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_5"},
            {"name": "卞城王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_6"},
            {"name": "泰山王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_7"},
            {"name": "都市王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_8"},
            {"name": "平等王", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_9"},
            {"name": "转轮王", "permissions": ["soul.read", "reincarn.create", "reincarn.execute"], "region_scope": "hall_10"},
            {"name": "判官", "permissions": ["soul.read", "trial.create", "trial.read", "trial.update"], "region_scope": "hall_*"},
            {"name": "黑白无常", "permissions": ["soul.create", "soul.read"], "region_scope": "all"},
            {"name": "牛头马面", "permissions": ["soul.read", "penalty.execute"], "region_scope": "all"},
            {"name": "孟婆", "permissions": ["soul.read", "reincarn.execute"], "region_scope": "all"},
            {"name": "鬼卒/夜叉", "permissions": ["soul.create", "soul.read", "penalty.execute"], "region_scope": "local"},
            {"name": "典籍官", "permissions": ["soul.read", "soul.update", "soul.delete", "trial.read"], "region_scope": "all"},
            {"name": "日夜游神", "permissions": ["soul.read"], "region_scope": "all"},
            {"name": "城隍", "permissions": ["soul.create", "soul.read"], "region_scope": "city"},
            {"name": "土地神", "permissions": ["soul.create", "soul.read"], "region_scope": "village"},
            {"name": "钟馗", "permissions": ["soul.create", "soul.read", "trial.create", "trial.read"], "region_scope": "all"},
            {"name": "系统管理员", "permissions": ["admin"], "region_scope": "system"},
        ]

        role_map = {}
        for r in roles_data:
            role = Role(name=r["name"], permissions=r["permissions"], region_scope=r["region_scope"])
            db.session.add(role)
            db.session.flush()
            role_map[r["name"]] = role.id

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
            user = User(username=u["username"], full_name=u["full_name"], role_id=role_map[u["role"]])
            user.set_password("password123")
            db.session.add(user)

        souls_data = [
            {"name": "张三", "death_time": datetime.now() - timedelta(days=5), "death_cause": "病故", "hometown": "南京", "current_step": "captured"},
            {"name": "李四", "death_time": datetime.now() - timedelta(days=3), "death_cause": "意外", "hometown": "北京", "current_step": "registered"},
            {"name": "王五", "death_time": datetime.now() - timedelta(days=1), "death_cause": "老逝", "hometown": "上海", "current_step": "pre_trial"},
        ]

        for s in souls_data:
            soul = Soul(**s)
            db.session.add(soul)

        db.session.commit()
        print(f"数据库初始化完成! 已创建 {len(roles_data)} 个角色, {len(users_data)} 个用户")
        print("默认密码: password123")

if __name__ == '__main__':
    init_database()
