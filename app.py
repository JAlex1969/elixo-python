from flask import Flask
from config import Config
from database.db import set_database_path, init_db
import os

def create_app():
    """Application factory pattern"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Set database path
    set_database_path(app.config['DATABASE_PATH'])
    
    # Initialize database if it doesn't exist
    if not os.path.exists(app.config['DATABASE_PATH']):
        print("Initializing database...")
        init_db()
    
    # Register blueprints
    from routes.auth import auth_bp
    from routes.api import api_bp
    from routes.pages import pages_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(pages_bp)
    
    return app

if __name__ == '__main__':
    app = create_app()
    print("=" * 50)
    print("E-Lixo Zero Lisboa - Flask Application")
    print("=" * 50)
    print(f"Running on http://localhost:5000")
    print("Press CTRL+C to quit")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)
