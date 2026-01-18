"""
HELIX Demo Application - Simple Flask API
Main application entry point
"""

from flask import Flask, jsonify
from api.users import users_bp
from utils.database import init_db


def create_app():
    """
    Create and configure the Flask application.
    
    Returns:
        Flask: Configured Flask application
    """
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'helix-demo-secret-key'
    app.config['DEBUG'] = True
    
    # Initialize database with sample data
    init_db()
    
    # Register blueprints
    app.register_blueprint(users_bp, url_prefix='/api')
    
    @app.route('/')
    def home():
        """Home endpoint with API information."""
        return jsonify({
            'name': 'HELIX Demo API',
            'version': '1.0.0',
            'endpoints': [
                '/api/users',
                '/api/users/<id>'
            ]
        })
    
    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
