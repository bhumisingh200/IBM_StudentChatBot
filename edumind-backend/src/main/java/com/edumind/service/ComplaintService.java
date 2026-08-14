package com.edumind.service;

import com.edumind.model.ComplaintTicket;
import com.edumind.repository.ComplaintTicketRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class ComplaintService {

    @Autowired
    private ComplaintTicketRepository complaintTicketRepository;

    public ComplaintTicket createTicket(ComplaintTicket ticket) {
        return complaintTicketRepository.save(ticket);
    }

    public List<ComplaintTicket> getUserTickets(Long userId) {
        return complaintTicketRepository.findByUserIdOrderByCreatedAtDesc(userId);
    }

    public List<ComplaintTicket> getAllTickets() {
        return complaintTicketRepository.findAllByOrderByCreatedAtDesc();
    }
}
