# HELIX Demo Code

Minimal Flask application for testing the Code Intelligence Agent.

## Features

- 2 API endpoints for user management
- 3 test cases
- Clean, simple structure

## Setup

```bash
pip install -r requirements.txt
python app.py
```

## API Endpoints

- `GET /api/users` - List all users
- `GET /api/users/<id>` - Get user by ID

## Testing

```bash
pytest tests/
```

## Structure

```
helix_demo_code/
├── app.py              # Main Flask app
├── api/
│   └── users.py        # User API (2 endpoints)
├── models/
│   └── user.py         # User model
├── utils/
│   ├── database.py     # Mock database
│   └── validators.py   # Input validation
└── tests/
    └── test_users.py   # 3 test cases
```
