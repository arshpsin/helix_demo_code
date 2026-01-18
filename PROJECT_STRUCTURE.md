# HELIX Demo Code - Simplified Project Structure

Minimal Flask application with just 2 API endpoints for easy testing.

## 📁 Project Structure

```
helix_demo_code/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # Documentation
│
├── api/                        # API endpoints
│   ├── __init__.py
│   └── users.py               # User API (2 endpoints)
│
├── models/                     # Data models
│   ├── __init__.py
│   └── user.py                # User model
│
├── utils/                      # Utilities
│   ├── __init__.py
│   ├── database.py            # Mock database
│   └── validators.py          # Input validation
│
└── tests/                      # Tests
    ├── __init__.py
    └── test_users.py          # 3 test cases
```

## 📊 Statistics

- **Total Files**: 10 Python files
- **Lines of Code**: ~200 lines
- **API Endpoints**: 2 REST endpoints
- **Models**: 1 model (User)
- **Test Cases**: 3 tests
- **Functions**: 8 functions
- **Classes**: 2 classes

## 🎯 Perfect for Testing

### Tool 1: clone_repository ✅
- Public GitHub repository
- Main branch
- Multiple contributors (you can add more commits)

### Tool 2: analyze_repository ✅
- Multiple Python files
- Functions with parameters and return types
- Classes with methods
- Docstrings throughout
- Type hints
- Decorators
- Various complexity levels

### Tool 3: analyze_code_changes ✅
- Initial commit creates all files
- You can make changes to test the structured format
- Modified/deleted/created files will be tracked

### Tool 4: get_api_endpoints ✅
- 15+ Flask route decorators
- GET, POST, PUT, DELETE methods
- Path parameters
- Query parameters
- Request body handling

### Tool 5: map_tests_to_code ✅
- Test files in `tests/` directory
- Tests follow pytest conventions
- Test functions named `test_*`
- Tests map to API endpoints and models
- Good coverage of main functionality

## 🔍 What the Agent Will Discover

### API Endpoints Found
```python
GET  /api/users
POST /api/users
GET  /api/users/<int:user_id>
PUT  /api/users/<int:user_id>
DELETE /api/users/<int:user_id>

GET  /api/products
GET  /api/products/<int:product_id>
POST /api/products

GET  /api/orders
GET  /api/orders/<int:order_id>
POST /api/orders

GET  /
GET  /health
```

### Classes Found
```python
# Models
- User
- Product
- Order
- OrderItem
- Database

# Each with methods and attributes
```

### Functions Found
```python
# API endpoints (15+)
- get_users()
- create_user()
- get_product()
- create_order()
# ... and more

# Utility functions
- validate_email()
- validate_user_data()
- calculate_discount()
- apply_promo_code()
# ... and more
```

### Features Detected
```python
- framework_flask
- decorators
- type_hints
- docstrings
- async_support (in some functions)
- pytest_testing
```

### Test Coverage
```python
# Tests map to:
- api/users.py → tests/test_users.py
- api/products.py → tests/test_products.py
- api/orders.py → tests/test_orders.py
- models/*.py → tests/test_models.py
```

## 🚀 How to Use

### 1. Push to GitHub
```bash
cd /Users/arshpreetsingh/Desktop/AI-Workspace/helix_demo_code
git init
git add .
git commit -m "Initial commit: Flask demo app"
git remote add origin https://github.com/arshpsin/helix_demo_code.git
git push -u origin main
```

### 2. Test with Code Intelligence Agent
```python
from dt_code_intelligence_agent.tools import *

# Clone
result = clone_repository("https://github.com/arshpsin/helix_demo_code.git")

# Analyze
analysis = analyze_repository("./repos/helix_demo_code")

# Find APIs
apis = get_api_endpoints("./repos/helix_demo_code")

# Map tests
tests = map_tests_to_code("./repos/helix_demo_code")

# Track changes
changes = analyze_code_changes("./repos/helix_demo_code")
```

## ✅ Validation

This demo code validates that the Code Intelligence Agent can:

- ✅ Clone repositories from GitHub
- ✅ Parse Python files with AST
- ✅ Extract Flask API endpoints
- ✅ Find functions and classes
- ✅ Identify decorators and type hints
- ✅ Discover test files
- ✅ Map tests to source code
- ✅ Calculate complexity
- ✅ Track file changes
- ✅ Generate structured output

Perfect for comprehensive testing! 🎉
