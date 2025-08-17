from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from app.models import Chat, Message, db

chat = Blueprint('chat', __name__)

@chat.route('/')
@login_required
def index():
    chats = Chat.query.filter_by(user_id=current_user.id).order_by(Chat.updated_at.desc()).all()
    return render_template('chat/index.html', chats=chats)

@chat.route('/chat/<int:chat_id>')
@login_required
def view_chat(chat_id):
    chat = Chat.query.get_or_404(chat_id)
    if chat.user_id != current_user.id:
        return "Unauthorized", 403
    
    messages = Message.query.filter_by(chat_id=chat_id).order_by(Message.timestamp).all()
    chats = Chat.query.filter_by(user_id=current_user.id).order_by(Chat.updated_at.desc()).all()
    
    return render_template('chat/index.html', current_chat=chat, messages=messages, chats=chats)
