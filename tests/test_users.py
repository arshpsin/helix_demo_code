"""Tests for user API endpoints."""

import pytest
from app import create_app


@pytest.fixture
def client():
    """Create test client."""
    app = create_app()
    app.config['TESTING'] = True
    
    with app.test_client() as client:
        yield client


def test_get_users(client):
    """Test getting all users."""
    response = client.get('/api/users')
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] is True
    assert 'users' in data
    assert data['count'] == 2


def test_get_user_by_id(client):
    """Test getting user by ID."""
    response = client.get('/api/users/1')
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] is True
    assert data['user']['id'] == 1
    assert data['user']['name'] == 'John Doe'


def test_get_nonexistent_user(client):
    """Test getting nonexistent user."""
    response = client.get('/api/users/999')
    
    assert response.status_code == 404
    data = response.get_json()
    assert data['success'] is False
    assert 'error' in data
