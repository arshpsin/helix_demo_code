package com.helix.demo.controller;

import com.helix.demo.model.User;
import com.helix.demo.service.UserService;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.WebMvcTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.test.web.servlet.MockMvc;

import java.util.Arrays;
import java.util.List;

import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

/**
 * Tests for UserController
 */
@WebMvcTest(UserController.class)
public class UserControllerTest {
    
    @Autowired
    private MockMvc mockMvc;
    
    @MockBean
    private UserService userService;
    
    @Test
    public void testGetAllUsers() throws Exception {
        // Setup
        User user1 = new User(1L, "John Doe", "john@example.com", "admin");
        User user2 = new User(2L, "Jane Smith", "jane@example.com", "user");
        List<User> users = Arrays.asList(user1, user2);
        
        when(userService.getAllUsers()).thenReturn(users);
        
        // Test
        mockMvc.perform(get("/api/users"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$").isArray())
                .andExpect(jsonPath("$.length()").value(2));
    }
    
    @Test
    public void testGetUserById() throws Exception {
        // Setup
        User user = new User(1L, "John Doe", "john@example.com", "admin");
        
        when(userService.getUserById(1L)).thenReturn(user);
        
        // Test
        mockMvc.perform(get("/api/users/1"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.id").value(1))
                .andExpect(jsonPath("$.name").value("John Doe"))
                .andExpect(jsonPath("$.email").value("john@example.com"));
    }
    
    @Test
    public void testGetUserByIdNotFound() throws Exception {
        // Setup
        when(userService.getUserById(999L)).thenReturn(null);
        
        // Test
        mockMvc.perform(get("/api/users/999"))
                .andExpect(status().isNotFound());
    }
}
