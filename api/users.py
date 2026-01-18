"""
User Management API
Simple user CRUD operations
"""

from flask import Blueprint, jsonify, request
from utils.validators import validate_user_data
from utils.database import get_db
from models.user import User


users_bp = Blueprint('users', __name__)


@users_bp.route('/users', methods=['GET'])
def get_users():
    """
    Get all users.
    
    Returns:
        JSON response with list of users
    """
    db = get_db()
    users = db.get_all_users()
    return jsonify({
        'success': True,
        'count': len(users),
        'users': users
    })


@users_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """
    Get user by ID.
    
    Args:
        user_id: User ID to retrieve
        
    Returns:
        JSON response with user data
    """
    db = get_db()
    user = db.get_user_by_id(user_id)
    
    if not user:
        return jsonify({
            'success': False,
            'error': 'User not found'
        }), 404
    
    return jsonify({
        'success': True,
        'user': user
    })
