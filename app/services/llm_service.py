import openai
import os
from flask import current_app
from app.models import Message

def get_ai_response(chat_id):
    """Generate streaming AI response for a chat"""
    # Get conversation history
    messages = Message.query.filter_by(chat_id=chat_id).order_by(Message.timestamp).all()
    
    # Format for OpenAI API
    conversation = []
    for msg in messages:
        conversation.append({
            "role": msg.role,
            "content": msg.content
        })
    
    # Check if OpenAI API key is configured in .env file only
    api_key = current_app.config.get('OPENAI_API_KEY')
    
    # For development/testing - simple echo bot if no OpenAI key from .env
    if not api_key or api_key == 'your-openai-api-key-here' or api_key.strip() == '':
        user_message = conversation[-1]['content'] if conversation else "Hello"
        responses = [
            f"🤖 Echo Bot Response: '{user_message}'",
            "\n\n📝 **Demo Mode Active**",
            "\n\nThis is a demo response since no OpenAI API key is configured in your .env file.",
            "\n\n🔑 **To enable real AI responses:**",
            "\n1. Get an OpenAI API key from https://platform.openai.com/",
            "\n2. Add it to your .env file: `OPENAI_API_KEY=your_actual_key`",
            "\n3. Restart the application",
            "\n\n✨ **Note**: This app only uses the API key from your .env file, not system environment variables.",
            "\n\n🚀 For now, enjoy the demo with full UI features like markdown rendering, syntax highlighting, and copy-to-clipboard!"
        ]
        
        for response_part in responses:
            for char in response_part:
                yield char
        return
    
    # Stream response from OpenAI using only .env file API key
    try:
        # Initialize OpenAI client with explicit API key from .env file only
        client = openai.OpenAI(
            api_key=api_key  # This comes only from .env file, not system environment
        )
        
        # Get user preferences from the database
        from flask_login import current_user
        model = current_user.default_model if current_user.is_authenticated else current_app.config['DEFAULT_MODEL']
        user_temperature = current_user.temperature if current_user.is_authenticated else 0.7
        max_tokens = current_user.max_tokens if current_user.is_authenticated else None
        
        # Handle model-specific parameter restrictions
        gpt5_models = ['gpt-5', 'gpt-5-mini', 'gpt-5-nano']
        is_gpt5_model = any(model.startswith(gpt5) for gpt5 in gpt5_models)
        
        # Prepare API parameters
        api_params = {
            'model': model,
            'messages': conversation,
            'stream': True
        }
        
        # Add temperature parameter based on model capabilities
        if is_gpt5_model:
            # All GPT-5 models only support default temperature of 1
            api_params['temperature'] = 1
        else:
            # GPT-4 and older models support custom temperature
            api_params['temperature'] = user_temperature
        
        # Only add token limit if user has set one (0 or None = unlimited)
        if max_tokens and max_tokens > 0:
            # Determine which token parameter to use based on model
            gpt5_models = ['gpt-5', 'gpt-5-mini', 'gpt-5-nano']
            use_new_param = any(model.startswith(gpt5) for gpt5 in gpt5_models)
            
            if use_new_param:
                api_params['max_completion_tokens'] = max_tokens
            else:
                api_params['max_tokens'] = max_tokens
        
        response = client.chat.completions.create(**api_params)
        
        for chunk in response:
            if chunk.choices and len(chunk.choices) > 0:
                delta = chunk.choices[0].delta
                if hasattr(delta, 'content') and delta.content is not None:
                    yield delta.content
    
    except Exception as e:
        # Provide more detailed error information
        error_msg = f"Error communicating with AI service: {str(e)}"
        print(f"OpenAI API Error: {e}")  # Log to console for debugging
        yield error_msg
