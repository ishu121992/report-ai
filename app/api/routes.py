from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.models import Chat, Message, User, db
from app.services.file_processor import process_uploaded_file

api = Blueprint('api', __name__)

@api.route('/user/theme', methods=['POST'])
@login_required
def update_theme():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
        
    theme = data.get('theme')
    if theme in ['light', 'dark']:
        current_user.theme = theme
        db.session.commit()
        return jsonify({'success': True})
    return jsonify({'error': 'Invalid theme'}), 400

@api.route('/chat/<int:chat_id>/rename', methods=['POST'])
@login_required
def rename_chat(chat_id):
    chat = Chat.query.get_or_404(chat_id)
    if chat.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    new_title = data.get('title', '').strip()
    if not new_title:
        return jsonify({'error': 'Title cannot be empty'}), 400
    
    chat.title = new_title[:200]  # Limit length
    db.session.commit()
    
    return jsonify({'success': True, 'title': chat.title})

@api.route('/chat/<int:chat_id>', methods=['DELETE'])
@login_required
def delete_chat(chat_id):
    chat = Chat.query.get_or_404(chat_id)
    if chat.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    db.session.delete(chat)
    db.session.commit()
    
    return jsonify({'success': True})

@api.route('/user/settings', methods=['GET', 'POST'])
@login_required
def user_settings():
    if request.method == 'POST':
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Update default model
        if 'default_model' in data:
            default_model = data.get('default_model')
            valid_models = [
                'gpt-3.5-turbo', 'gpt-4', 'gpt-4-turbo', 'gpt-4o', 'gpt-4o-mini',
                'gpt-5', 'gpt-5-mini', 'gpt-5-nano'
            ]
            if default_model in valid_models:
                current_user.default_model = default_model
            else:
                return jsonify({'error': 'Invalid model'}), 400
        
        # Update temperature (removed restrictions)
        if 'temperature' in data:
            temperature = data.get('temperature')
            if isinstance(temperature, (int, float)) and 0 <= temperature <= 2:
                current_user.temperature = float(temperature)
            else:
                return jsonify({'error': 'Invalid temperature (0-2)'}), 400
        
        # Update max tokens (0 = unlimited)
        if 'max_tokens' in data:
            max_tokens = data.get('max_tokens')
            if isinstance(max_tokens, int) and max_tokens >= 0:
                current_user.max_tokens = max_tokens
            else:
                return jsonify({'error': 'Invalid max_tokens (must be 0 or positive)'}), 400
        
        # Update auto save
        if 'auto_save' in data:
            auto_save = data.get('auto_save')
            if isinstance(auto_save, bool):
                current_user.auto_save = auto_save
            else:
                return jsonify({'error': 'Invalid auto_save'}), 400
        
        try:
            db.session.commit()
            return jsonify({'success': True})
        except Exception as e:
            db.session.rollback()
            return jsonify({'error': 'Failed to save settings'}), 500
    
    return jsonify({
        'theme': current_user.theme,
        'default_model': current_user.default_model,
        'temperature': current_user.temperature,
        'max_tokens': current_user.max_tokens,
        'auto_save': current_user.auto_save
    })

@api.route('/file/upload', methods=['POST'])
@login_required
def upload_file():
    """Handle file upload and text extraction"""
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Read file content
        file_content = file.read()
        filename = file.filename
        
        # Process the file
        extracted_text, file_info = process_uploaded_file(file_content, filename)
        
        # Return the results
        return jsonify({
            'success': True,
            'filename': filename,
            'extracted_text': extracted_text,
            'file_info': {
                'size_mb': file_info['size_mb'],
                'mime_type': file_info['mime_type'],
                'is_supported': file_info['is_supported'],
                'processor': file_info['processor']
            }
        })
        
    except Exception as e:
        return jsonify({
            'error': f'Failed to process file: {str(e)}',
            'success': False
        }), 500
