package com.edumind.repository;

import com.edumind.model.ComplaintTicket;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface ComplaintTicketRepository extends JpaRepository<ComplaintTicket, Long> {
    List<ComplaintTicket> findByUserIdOrderByCreatedAtDesc(Long userId);
    List<ComplaintTicket> findAllByOrderByCreatedAtDesc();
}
