from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from app.models import User, Chat, Message, db
from datetime import datetime, timedelta
from functools import wraps

admin = Blueprint('admin', __name__)

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            return "Access denied. Admin privileges required.", 403
        return f(*args, **kwargs)
    return decorated_function

@admin.route('/dashboard')
@login_required
@admin_required
def dashboard():
    # Get statistics
    total_users = User.query.count()
    total_chats = Chat.query.count()
    total_messages = Message.query.count()
    
    # Users registered in the last 7 days
    week_ago = datetime.utcnow() - timedelta(days=7)
    new_users = User.query.filter(User.created_at >= week_ago).count()
    
    # Recent activity
    recent_chats = Chat.query.order_by(Chat.updated_at.desc()).limit(10).all()
    recent_users = User.query.order_by(User.created_at.desc()).limit(10).all()
    
    # Most active users
    active_users = db.session.query(
        User, db.func.count(Chat.id).label('chat_count')
    ).join(Chat).group_by(User.id).order_by(
        db.func.count(Chat.id).desc()
    ).limit(10).all()
    
    stats = {
        'total_users': total_users,
        'total_chats': total_chats,
        'total_messages': total_messages,
        'new_users': new_users,
        'recent_chats': recent_chats,
        'recent_users': recent_users,
        'active_users': active_users
    }
    
    return render_template('admin/dashboard.html', stats=stats)

@admin.route('/api/stats')
@login_required
@admin_required
def api_stats():
    # Daily message counts for the last 7 days
    days = []
    message_counts = []
    
    for i in range(6, -1, -1):
        day = datetime.utcnow() - timedelta(days=i)
        day_start = day.replace(hour=0, minute=0, second=0, microsecond=0)
        day_end = day_start + timedelta(days=1)
        
        count = Message.query.filter(
            Message.timestamp >= day_start,
            Message.timestamp < day_end
        ).count()
        
        days.append(day.strftime('%m/%d'))
        message_counts.append(count)
    
    return jsonify({
        'days': days,
        'message_counts': message_counts
    })
