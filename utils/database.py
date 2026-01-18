"""Database mock utilities."""

# Simple in-memory database
_db = {'users': []}
_next_id = {'users': 1}


class Database:
    """Mock database for demo purposes."""
    
    def __init__(self):
        """Initialize database instance."""
        self.data = _db
    
    def get_all_users(self):
        """Get all users."""
        return self.data['users']
    
    def get_user_by_id(self, user_id):
        """Get user by ID."""
        for user in self.data['users']:
            if user['id'] == user_id:
                return user
        return None


def init_db():
    """Initialize database with sample data."""
    global _next_id, _db
    
    # Clear existing data
    _db['users'] = []
    _next_id['users'] = 1
    
    # Add sample users
    from models.user import User
    
    user1 = User('John Doe', 'john@example.com', 'admin')
    user1.id = _next_id['users']
    _next_id['users'] += 1
    _db['users'].append(user1.to_dict())
    
    user2 = User('Jane Smith', 'jane@example.com', 'user')
    user2.id = _next_id['users']
    _next_id['users'] += 1
    _db['users'].append(user2.to_dict())


def get_db():
    """Get database instance."""
    return Database()
