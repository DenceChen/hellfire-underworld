from flask import Flask, send_file
from app.extensions import db, login_manager
from app.config import Config

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)

    # 导入并注册蓝图
    from app.routes import auth, souls, trials, penalties, reincarns, users, dashboard, announcements, audit
    app.register_blueprint(auth.bp)
    app.register_blueprint(souls.bp)
    app.register_blueprint(trials.bp)
    app.register_blueprint(penalties.bp)
    app.register_blueprint(reincarns.bp)
    app.register_blueprint(users.bp)
    app.register_blueprint(dashboard.bp)
    app.register_blueprint(announcements.bp)
    app.register_blueprint(audit.bp)

    @app.route('/')
    def index():
        return send_file('../static/index.html')

    return app
