# HELIX Demo Code - Java Branch

Spring Boot application with REST API endpoints.

## API Endpoints

- `GET /api/users` - List all users
- `GET /api/users/{id}` - Get user by ID

## Running

```bash
mvn spring-boot:run
```

## Testing

```bash
mvn test
```

## Structure

```
java/
├── src/main/java/com/helix/demo/
│   ├── HelixDemoApplication.java
│   ├── controller/
│   │   └── UserController.java    # 2 API endpoints
│   ├── model/
│   │   └── User.java
│   └── service/
│       └── UserService.java
└── src/test/java/com/helix/demo/
    └── controller/
        └── UserControllerTest.java  # 3 test cases
```
