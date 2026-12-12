"""Application factory. Initialization and data imports are always explicit."""
import os
import secrets
from datetime import timedelta
from pathlib import Path
from flask import Flask, render_template
from werkzeug.exceptions import HTTPException


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SQLALCHEMY_DATABASE_URI=os.environ.get('DATABASE_URL') or 'sqlite:///beasiswa.sqlite3',
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        SECRET_KEY=os.environ.get('SECRET_KEY') or secrets.token_hex(32),
        MAX_CONTENT_LENGTH=5 * 1024 * 1024,
        MODEL_DIR=os.path.join(app.instance_path, 'models'),
        SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Lax',
        SESSION_COOKIE_SECURE=os.environ.get('COOKIE_SECURE') == '1',
        PERMANENT_SESSION_LIFETIME=timedelta(hours=2),
    )
    app.config.update(test_config or {})
    from .store import db
    from .security import secure
    from .views import bp as web
    from .manage import bp as manage
    from .intake import bp as intake
    from .commands import register
    db.init_app(app)
    if app.config.get('SCHEMA_RELATIONAL'):
        from . import relational  # register the v2 relations before any request
    secure(app)
    for bp in (web, manage, intake):
        app.register_blueprint(bp)
    register(app)

    @app.errorhandler(HTTPException)
    def http_error(err):
        return render_template('error.html', message=err.description, status=err.code), err.code
    return app
