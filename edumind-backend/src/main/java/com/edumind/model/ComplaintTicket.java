package com.edumind.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "complaint_tickets")
public class ComplaintTicket {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private Long userId;

    private String studentName;

    @Column(length = 1000)
    private String description;

    private String category;

    private String subcategory;

    private String priority;

    private String status; // PENDING, IN_PROGRESS, RESOLVED

    private LocalDateTime createdAt;

    public ComplaintTicket() {
        this.createdAt = LocalDateTime.now();
        this.status = "PENDING";
    }

    public ComplaintTicket(Long userId, String studentName, String description, String category, String subcategory, String priority) {
        this();
        this.userId = userId;
        this.studentName = studentName;
        this.description = description;
        this.category = category;
        this.subcategory = subcategory;
        this.priority = priority;
    }

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public Long getUserId() { return userId; }
    public void setUserId(Long userId) { this.userId = userId; }

    public String getStudentName() { return studentName; }
    public void setStudentName(String studentName) { this.studentName = studentName; }

    public String getDescription() { return description; }
    public void setDescription(String description) { this.description = description; }

    public String getCategory() { return category; }
    public void setCategory(String category) { this.category = category; }

    public String getSubcategory() { return subcategory; }
    public void setSubcategory(String subcategory) { this.subcategory = subcategory; }

    public String getPriority() { return priority; }
    public void setPriority(String priority) { this.priority = priority; }

    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }
}
