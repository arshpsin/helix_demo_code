"""User model."""

from datetime import datetime


class User:
    """
    User model representing a system user.
    
    Attributes:
        id: User ID
        name: User's full name
        email: User's email address
        role: User role (user, admin, manager)
        created_at: Account creation timestamp
    """
    
    def __init__(self, name, email, role='user', user_id=None):
        """
        Initialize a User instance.
        
        Args:
            name: User's full name
            email: User's email address
            role: User role (default: 'user')
            user_id: Optional user ID
        """
        self.id = user_id
        self.name = name
        self.email = email
        self.role = role
        self.created_at = datetime.now()
    
    def to_dict(self):
        """
        Convert user to dictionary.
        
        Returns:
            Dictionary representation of user
        """
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def is_admin(self):
        """
        Check if user has admin role.
        
        Returns:
            True if user is admin
        """
        return self.role == 'admin'
    
    def update(self, **kwargs):
        """Update user attributes."""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
