# Simple HELIX Demo - Minimal Structure

A minimal Flask application with just 2 API endpoints for easy testing.

## 📁 Files (10 files total)

```
helix_demo_code/
├── app.py                  # Main Flask application
├── requirements.txt        # Dependencies
├── README.md              # Documentation
│
├── api/
│   ├── __init__.py
│   └── users.py           # 2 API endpoints
│
├── models/
│   ├── __init__.py
│   └── user.py            # User model class
│
├── utils/
│   ├── __init__.py
│   ├── database.py        # Simple mock database
│   └── validators.py      # Email validation
│
└── tests/
    ├── __init__.py
    └── test_users.py      # 3 test cases
```

## 🎯 What's Included

### 2 API Endpoints
1. `GET /api/users` - List all users
2. `GET /api/users/<id>` - Get user by ID

### 1 Model
- `User` class with methods

### 3 Test Cases
1. `test_get_users()` - Test getting all users
2. `test_get_user_by_id()` - Test getting specific user
3. `test_get_nonexistent_user()` - Test 404 error

## 📊 Statistics

- **Files**: 10 Python files
- **Lines of Code**: ~200 lines
- **API Endpoints**: 2
- **Test Cases**: 3
- **Functions**: 8
- **Classes**: 2

## 🚀 Quick Start

### 1. Push to GitHub

```bash
cd /Users/arshpreetsingh/Desktop/AI-Workspace/helix_demo_code
git init
git add .
git commit -m "Simple Flask demo with 2 APIs"
git remote add origin https://github.com/arshpsin/helix_demo_code.git
git branch -M main
git push -u origin main
```

### 2. Test with Agent

```python
from dt_code_intelligence_agent.tools import (
    clone_repository,
    analyze_repository,
    get_api_endpoints,
    map_tests_to_code
)

# Clone
clone_repository("https://github.com/arshpsin/helix_demo_code.git")

# Analyze
analyze_repository("./repos/helix_demo_code")

# Find APIs (will find 2)
get_api_endpoints("./repos/helix_demo_code")

# Map tests (will find 3 test cases)
map_tests_to_code("./repos/helix_demo_code")
```

## ✅ Perfect for Testing

- ✅ Simple structure (easy to understand)
- ✅ Has API endpoints (endpoint detection)
- ✅ Has test files (test mapping)
- ✅ Has classes and functions (AST parsing)
- ✅ Has docstrings (code quality)
- ✅ Minimal but complete

**Clean, simple, and ready to test! 🎉**
