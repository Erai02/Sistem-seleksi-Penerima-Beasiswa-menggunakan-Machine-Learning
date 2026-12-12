"""Session verification, anti-CSRF and server-side access policy."""
from functools import wraps
import hashlib
import hmac
import secrets
from flask import abort, g, redirect, request, session, url_for


def csrf_token():
    if '_csrf' not in session:
        session['_csrf'] = secrets.token_urlsafe(32)
    return session['_csrf']


def bind_login(user):
    session.clear()
    session.permanent = True
    session['uid'] = user.id
    session['auth'] = _auth_stamp(user)


def _auth_stamp(user):
    # Never put the database password hash in the signed (readable) cookie.
    from flask import current_app
    key = current_app.secret_key
    if not key:
        raise RuntimeError('Kunci sesi belum dikonfigurasi.')
    return hmac.new(key.encode() if isinstance(key, str) else key,
                    f'{user.id}:{user.role}:{user.password_hash}'.encode(), hashlib.sha256).hexdigest()


def secure(app):
    from .store import User, db
    app.jinja_env.globals['csrf_token'] = csrf_token

    @app.before_request
    def check_request():
        if request.endpoint == 'static':
            return
        uid = session.get('uid')
        g.user = db.session.get(User, uid) if type(uid) is int else None
        if uid is not None and (g.user is None or not hmac.compare_digest(
                _auth_stamp(g.user), session.get('auth', ''))):
            session.clear()
            g.user = None
        if request.method not in ('GET', 'HEAD', 'OPTIONS'):
            expected = session.get('_csrf', '')
            supplied = request.form.get('csrf_token', '')
            if not expected or not hmac.compare_digest(expected.encode(), supplied.encode()):
                abort(400, description='Sesi formulir tidak valid. Muat ulang halaman.')

    @app.after_request
    def protect(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['Referrer-Policy'] = 'no-referrer'
        response.headers['X-Frame-Options'] = 'DENY'
        if request.endpoint != 'static':
            response.headers['Cache-Control'] = 'no-store'
        return response


def roles(*allowed):
    def decorate(view):
        @wraps(view)
        def check(*args, **kwargs):
            if g.user is None:
                return redirect(url_for('web.login'))
            if g.user.role not in allowed:
                abort(403, description='Peran Anda tidak memiliki akses ke tindakan ini.')
            return view(*args, **kwargs)
        return check
    return decorate
