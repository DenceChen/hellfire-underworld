from flask import Flask
from app.extensions import db, login_manager
from app.config import Config

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)

    # 临时注释掉路由导入，稍后会添加
    # from app.routes import auth, souls, trials, penalties, reincarns, users, dashboard, announcements
    # app.register_blueprint(auth.bp)
    # ...

    return app
