# Testing with Code Intelligence Agent

Once you've pushed this code to GitHub, use these commands to test all 5 core tools of the Code Intelligence Agent.

## Prerequisites

1. Push code to GitHub (see PUSH_TO_GITHUB.md)
2. Start the Code Intelligence Agent:
   ```bash
   cd /Users/arshpreetsingh/Desktop/AI-Workspace/platform/platform-ai-agentic/dt-code-intelligence-agent
   poetry run python -m dt_code_intelligence_agent.main
   ```

## Test Script

Create a file `test_helix_demo.py`:

```python
from dt_code_intelligence_agent.tools import (
    clone_repository,
    analyze_repository,
    analyze_code_changes,
    get_api_endpoints,
    map_tests_to_code
)
import json

print("=" * 80)
print("TESTING CODE INTELLIGENCE AGENT WITH HELIX DEMO CODE")
print("=" * 80)

# Test 1: Clone Repository
print("\n1️⃣ Testing clone_repository...")
result = clone_repository("https://github.com/arshpsin/helix_demo_code.git", "main")
data = json.loads(result)

if data['success']:
    print(f"✅ Cloned successfully!")
    print(f"   Repository: {data['repository']['name']}")
    print(f"   Local path: {data['repository']['local_path']}")
    print(f"   Total files: {data['repository']['total_files']}")
    print(f"   Languages: {list(data['repository']['language_stats'].keys())}")
    repo_path = data['repository']['local_path']
else:
    print(f"❌ Clone failed: {data.get('error')}")
    exit(1)

# Test 2: Analyze Repository
print("\n2️⃣ Testing analyze_repository...")
result = analyze_repository(repo_path)
data = json.loads(result)

if data['success']:
    print(f"✅ Analyzed successfully!")
    print(f"   Files analyzed: {data['total_files_analyzed']}")
    
    # Show some file details
    for file_path, analysis in list(data['files'].items())[:3]:
        print(f"\n   📄 {file_path}")
        print(f"      Language: {analysis['language']}")
        print(f"      Lines of code: {analysis['lines_of_code']}")
        print(f"      Entities: {analysis['entities_count']}")
        print(f"      Features: {', '.join(analysis['features'])}")
else:
    print(f"❌ Analysis failed: {data.get('error')}")

# Test 3: Get API Endpoints
print("\n3️⃣ Testing get_api_endpoints...")
result = get_api_endpoints(repo_path)
data = json.loads(result)

if data['success']:
    print(f"✅ Found {data['total_endpoints']} API endpoints!")
    
    for endpoint in data['endpoints'][:5]:  # Show first 5
        print(f"\n   🌐 {endpoint['method']} {endpoint['path']}")
        print(f"      Function: {endpoint['name']}")
        print(f"      File: {endpoint['file']} (line {endpoint['line']})")
else:
    print(f"❌ Endpoint extraction failed: {data.get('error')}")

# Test 4: Map Tests to Code
print("\n4️⃣ Testing map_tests_to_code...")
result = map_tests_to_code(repo_path)
data = json.loads(result)

if data['success']:
    print(f"✅ Created {data['total_mappings']} test mappings!")
    
    # Show some mappings
    for mapping in data['mappings'][:3]:
        print(f"\n   🧪 {mapping['source_entity']} in {mapping['source_file']}")
        print(f"      Tests: {mapping['test_count']}")
        print(f"      Coverage: {mapping['coverage']}%")
else:
    print(f"❌ Test mapping failed: {data.get('error')}")

# Test 5: Analyze Code Changes (requires commits)
print("\n5️⃣ Testing analyze_code_changes...")
result = analyze_code_changes(repo_path, max_commits=5)
data = json.loads(result)

if data['success']:
    print(f"✅ Analyzed changes!")
    print(f"\n   Summary:")
    print(f"      Total changes: {data['summary']['total_changes']}")
    print(f"      Modified files: {data['summary']['modified_count']}")
    print(f"      Created files: {data['summary']['created_count']}")
    print(f"      Deleted files: {data['summary']['deleted_count']}")
    
    # Show modified files
    if data['modified_files']:
        print(f"\n   📝 Modified Files:")
        for file_info in data['modified_files'][:3]:
            print(f"      {file_info['file_path']}")
            print(f"         +{file_info.get('lines_added', '0')} -{file_info.get('lines_deleted', '0')}")
else:
    print(f"❌ Change analysis failed: {data.get('error')}")

print("\n" + "=" * 80)
print("✅ ALL TESTS COMPLETE!")
print("=" * 80)
```

## Run the Test

```bash
cd /Users/arshpreetsingh/Desktop/AI-Workspace/platform/platform-ai-agentic/dt-code-intelligence-agent
poetry run python test_helix_demo.py
```

## Expected Output

You should see:
- ✅ Repository cloned
- ✅ 20+ Python files analyzed
- ✅ 15+ API endpoints found
- ✅ Test-to-code mappings created
- ✅ Changes analyzed (structured format)

## What the Agent Will Find

### Files to Analyze (10 files)
- `app.py` - Main Flask application
- `api/users.py` - User endpoints (2 APIs)
- `models/user.py` - User model
- `utils/database.py` - Mock database
- `utils/validators.py` - Input validation
- `tests/test_users.py` - Tests (3 test cases)

### API Endpoints (2)
- `GET /api/users` - List all users
- `GET /api/users/<id>` - Get user by ID

### Test Files (1)
- `tests/test_users.py` - 3 test cases mapping to user API

### Code Features Detected
- Flask framework
- API endpoints with decorators
- Type hints
- Docstrings
- Model classes

## Perfect for Testing Because It Has:

✅ **Simple Structure** - 10 Python files  
✅ **API Endpoints** - 2 Flask routes  
✅ **Classes & Functions** - Easy to understand  
✅ **Tests** - 3 test cases  
✅ **Clean Code** - Docstrings and type hints  

Clean, simple, and ready to test! 🚀
