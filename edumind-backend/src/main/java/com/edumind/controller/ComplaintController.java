package com.edumind.controller;

import com.edumind.model.ComplaintTicket;
import com.edumind.service.ComplaintService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/complaints")
public class ComplaintController {

    @Autowired
    private ComplaintService complaintService;

    @PostMapping("/create")
    public ResponseEntity<ComplaintTicket> createTicket(@RequestBody ComplaintTicket ticket) {
        ComplaintTicket saved = complaintService.createTicket(ticket);
        return ResponseEntity.ok(saved);
    }

    @GetMapping("/my-tickets/{userId}")
    public ResponseEntity<List<ComplaintTicket>> getMyTickets(@PathVariable Long userId) {
        List<ComplaintTicket> tickets = complaintService.getUserTickets(userId);
        return ResponseEntity.ok(tickets);
    }

    @GetMapping("/all")
    public ResponseEntity<List<ComplaintTicket>> getAllTickets() {
        List<ComplaintTicket> tickets = complaintService.getAllTickets();
        return ResponseEntity.ok(tickets);
    }
}
