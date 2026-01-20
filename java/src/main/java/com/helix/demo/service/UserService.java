package com.helix.demo.service;

import com.helix.demo.model.User;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.List;

/**
 * User service for business logic
 */
@Service
public class UserService {
    
    private List<User> users;
    
    public UserService() {
        // Initialize with sample data
        users = new ArrayList<>();
        users.add(new User(1L, "John Doe", "john@example.com", "admin"));
        users.add(new User(2L, "Jane Smith", "jane@example.com", "user"));
    }
    
    public List<User> getAllUsers() {
        return new ArrayList<>(users);
    }
    
    public User getUserById(Long id) {
        return users.stream()
                .filter(user -> user.getId().equals(id))
                .findFirst()
                .orElse(null);
    }
    
    public User createUser(User user) {
        // Generate new ID if not provided
        if (user.getId() == null) {
            Long maxId = users.stream()
                    .mapToLong(User::getId)
                    .max()
                    .orElse(0L);
            user.setId(maxId + 1);
        }
        users.add(user);
        return user;
    }
}
