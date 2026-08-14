package com.edumind.service;

import com.edumind.model.QuizResult;
import com.edumind.repository.QuizResultRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class QuizService {

    @Autowired
    private QuizResultRepository quizResultRepository;

    public QuizResult saveQuizResult(QuizResult result) {
        return quizResultRepository.save(result);
    }

    public List<QuizResult> getUserQuizHistory(Long userId) {
        return quizResultRepository.findByUserIdOrderByCompletedAtDesc(userId);
    }
}
