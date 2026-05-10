from app import create_app
from app.extensions import db

def init_database():
    app = create_app()
    with app.app_context():
        db.create_all()
        print("数据库初始化完成!")

if __name__ == '__main__':
    init_database()
