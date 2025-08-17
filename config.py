import os
from dotenv import dotenv_values

# Load environment variables only from .env file (not system environment)
env_vars = dotenv_values('.env')

class Config:
    SECRET_KEY = env_vars.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = env_vars.get('DATABASE_URL') or 'sqlite:///chatapp.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # OpenAI Configuration - only from .env file
    OPENAI_API_KEY = env_vars.get('OPENAI_API_KEY')
    DEFAULT_MODEL = env_vars.get('DEFAULT_MODEL') or 'gpt-5'
    
    # Flask-SocketIO Configuration
    ASYNC_MODE = 'threading'

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False
