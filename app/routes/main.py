from flask import Blueprint, render_template, session, redirect, url_for
from app.models.user import User, LoginLog

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    if 'user_id' in session:
        user = User.query.get(session['user_id'])
        if user is not None:
            return render_template('dashboard.html', user=user)
        else:
            session.clear()
            return redirect(url_for('auth.login'))
    return redirect(url_for('auth.login'))

@main_bp.route('/profile')
def profile():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    user = User.query.get(session['user_id'])
    if user is None:
        session.clear()
        return redirect(url_for('auth.login'))
    login_logs = LoginLog.query.filter_by(user_id=user.id).order_by(LoginLog.login_time.desc()).limit(10).all()
    return render_template('profile.html', user=user, login_logs=login_logs)
