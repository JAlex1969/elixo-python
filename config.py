import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Flask application configuration"""
    
    # Flask settings
    SECRET_KEY = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_ENV', 'development') == 'development'
    
    # Database settings
    DATABASE_PATH = os.getenv('DATABASE_PATH', 'database/elixo_zero_lisboa.db')
    
    # Encryption settings
    ENCRYPTION_KEY = os.getenv('ENCRYPTION_KEY', 'my-secret-key-123')
    
    # Session settings
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = 3600  # 1 hour
