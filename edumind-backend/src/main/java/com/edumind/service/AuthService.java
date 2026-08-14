package com.edumind.service;

import com.edumind.dto.AuthDTOs.*;
import com.edumind.model.User;
import com.edumind.repository.UserRepository;
import com.edumind.security.JwtTokenProvider;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;

@Service
public class AuthService {

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private PasswordEncoder passwordEncoder;

    @Autowired
    private JwtTokenProvider tokenProvider;

    public JwtAuthResponse register(RegisterRequest req) {
        if (userRepository.existsByEmail(req.getEmail())) {
            throw new RuntimeException("Email address is already registered!");
        }

        User user = new User(
                req.getEmail(),
                passwordEncoder.encode(req.getPassword()),
                req.getFullName(),
                req.getRollNumber(),
                req.getDepartment()
        );

        User saved = userRepository.save(user);
        String token = tokenProvider.generateToken(saved.getEmail());

        return new JwtAuthResponse(token, saved.getId(), saved.getEmail(), saved.getFullName(), saved.getRollNumber(), saved.getDepartment());
    }

    public JwtAuthResponse login(LoginRequest req) {
        User user = userRepository.findByEmail(req.getEmail())
                .orElseThrow(() -> new RuntimeException("Invalid email or password."));

        if (!passwordEncoder.matches(req.getPassword(), user.getPassword())) {
            throw new RuntimeException("Invalid email or password.");
        }

        String token = tokenProvider.generateToken(user.getEmail());
        return new JwtAuthResponse(token, user.getId(), user.getEmail(), user.getFullName(), user.getRollNumber(), user.getDepartment());
    }

    public User getUserByEmail(String email) {
        return userRepository.findByEmail(email).orElse(null);
    }
}
