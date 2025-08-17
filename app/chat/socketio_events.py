from flask_socketio import emit
from flask_login import current_user
from app import socketio
from app.models import Chat, Message, db
from app.services.llm_service import get_ai_response
from datetime import datetime

@socketio.on('send_message')
def handle_message(data):
    if not current_user.is_authenticated:
        emit('error', {'message': 'Authentication required'})
        return
    
    message_content = data.get('message', '').strip()
    chat_id = data.get('chat_id')
    attachments = data.get('attachments', [])
    
    # Check if we have either message content or attachments
    if not message_content and not attachments:
        emit('error', {'message': 'Message or attachment required'})
        return
    
    # Create new chat if none exists
    if not chat_id:
        # Create title from message content or first attachment
        if message_content:
            chat_title = message_content[:50] + '...' if len(message_content) > 50 else message_content
        elif attachments:
            chat_title = f"📎 {attachments[0]['filename']}"
        else:
            chat_title = "New Chat"
            
        chat = Chat(
            user_id=current_user.id,
            title=chat_title
        )
        db.session.add(chat)
        db.session.commit()
        chat_id = chat.id
        emit('chat_created', {'chat_id': chat_id, 'title': chat_title})
    else:
        # Update existing chat's updated_at timestamp
        chat = Chat.query.get(chat_id)
        if chat and chat.user_id == current_user.id:
            chat.updated_at = datetime.utcnow()
            db.session.commit()
    
    # Prepare the complete user message content (for AI context)
    complete_content = message_content
    
    # Add attachment information for AI context
    if attachments:
        attachment_context = "\n\n--- Attached Files ---\n"
        for attachment in attachments:
            attachment_context += f"📎 {attachment['filename']} ({attachment['fileInfo']['size_mb']}MB)\n"
            if attachment['extractedText'].strip():
                attachment_context += f"Content: {attachment['extractedText']}\n\n"
            else:
                attachment_context += "No text content extracted from this file.\n\n"
        complete_content += attachment_context
    
    # Save user message with attachments context
    user_message = Message(
        chat_id=chat_id,
        role='user',
        content=complete_content
    )
    db.session.add(user_message)
    db.session.commit()
    
    # Prepare attachments for display (without extracted text)
    display_attachments = []
    for attachment in attachments:
        display_attachments.append({
            'filename': attachment['filename'],
            'fileInfo': {
                'size_mb': attachment['fileInfo']['size_mb'],
                'mime_type': attachment['fileInfo']['mime_type']
            }
            # Note: extractedText is NOT included for display
        })
    
    # Emit user message with attachments for display (no extracted text)
    emit('message_received', {
        'role': 'user',
        'content': message_content,
        'attachments': display_attachments,
        'timestamp': user_message.timestamp.isoformat()
    })
    
    # Generate AI response with streaming
    def stream_response():
        ai_content = ""
        try:
            for chunk in get_ai_response(chat_id):
                ai_content += chunk
                emit('message_chunk', {'content': chunk})
            
            # Save complete AI message
            ai_message = Message(
                chat_id=chat_id,
                role='assistant',
                content=ai_content
            )
            db.session.add(ai_message)
            db.session.commit()
            
            emit('message_complete', {'timestamp': ai_message.timestamp.isoformat()})
        except Exception as e:
            emit('error', {'message': f'Error generating response: {str(e)}'})
    
    stream_response()

@socketio.on('connect')
def handle_connect():
    if current_user.is_authenticated:
        emit('connected', {'message': f'Welcome {current_user.username}!'})
    else:
        emit('error', {'message': 'Authentication required'})

@socketio.on('disconnect')
def handle_disconnect():
    pass
