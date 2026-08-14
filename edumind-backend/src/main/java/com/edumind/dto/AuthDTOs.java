package com.edumind.dto;

public class AuthDTOs {

    public static class LoginRequest {
        private String email;
        private String password;

        public String getEmail() { return email; }
        public void setEmail(String email) { this.email = email; }

        public String getPassword() { return password; }
        public void setPassword(String password) { this.password = password; }
    }

    public static class RegisterRequest {
        private String email;
        private String password;
        private String fullName;
        private String rollNumber;
        private String department;

        public String getEmail() { return email; }
        public void setEmail(String email) { this.email = email; }

        public String getPassword() { return password; }
        public void setPassword(String password) { this.password = password; }

        public String getFullName() { return fullName; }
        public void setFullName(String fullName) { this.fullName = fullName; }

        public String getRollNumber() { return rollNumber; }
        public void setRollNumber(String rollNumber) { this.rollNumber = rollNumber; }

        public String getDepartment() { return department; }
        public void setDepartment(String department) { this.department = department; }
    }

    public static class JwtAuthResponse {
        private String token;
        private String type = "Bearer";
        private Long userId;
        private String email;
        private String fullName;
        private String rollNumber;
        private String department;

        public JwtAuthResponse(String token, Long userId, String email, String fullName, String rollNumber, String department) {
            this.token = token;
            this.userId = userId;
            this.email = email;
            this.fullName = fullName;
            this.rollNumber = rollNumber;
            this.department = department;
        }

        public String getToken() { return token; }
        public String getType() { return type; }
        public Long getUserId() { return userId; }
        public String getEmail() { return email; }
        public String getFullName() { return fullName; }
        public String getRollNumber() { return rollNumber; }
        public String getDepartment() { return department; }
    }
}
