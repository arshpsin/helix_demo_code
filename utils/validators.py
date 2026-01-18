"""Input validation utilities."""

import re


def validate_email(email):
    """
    Validate email format.
    
    Args:
        email: Email string to validate
        
    Returns:
        True if email is valid
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_user_data(data):
    """
    Validate user creation data.
    
    Args:
        data: Dictionary with user data
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    required_fields = ['name', 'email']
    
    for field in required_fields:
        if field not in data:
            return False, f"Missing required field: {field}"
    
    if not validate_email(data['email']):
        return False, "Invalid email format"
    
    if len(data['name']) < 2:
        return False, "Name must be at least 2 characters"
    
    return True, None


def validate_product_data(data):
    """
    Validate product creation data.
    
    Args:
        data: Dictionary with product data
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    required_fields = ['name', 'price', 'category']
    
    for field in required_fields:
        if field not in data:
            return False, f"Missing required field: {field}"
    
    if data['price'] < 0:
        return False, "Price must be positive"
    
    if len(data['name']) < 3:
        return False, "Product name must be at least 3 characters"
    
    return True, None


def validate_order_data(data):
    """
    Validate order creation data.
    
    Args:
        data: Dictionary with order data
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    required_fields = ['user_id', 'items']
    
    for field in required_fields:
        if field not in data:
            return False, f"Missing required field: {field}"
    
    if not isinstance(data['items'], list) or len(data['items']) == 0:
        return False, "Order must contain at least one item"
    
    for item in data['items']:
        if 'product_id' not in item or 'quantity' not in item:
            return False, "Each item must have product_id and quantity"
        
        if item['quantity'] <= 0:
            return False, "Quantity must be positive"
    
    return True, None
