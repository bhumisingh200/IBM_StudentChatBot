package com.edumind.controller;

import com.edumind.model.QuizResult;
import com.edumind.service.QuizService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/quiz")
public class QuizController {

    @Autowired
    private QuizService quizService;

    @PostMapping("/save-result")
    public ResponseEntity<QuizResult> saveResult(@RequestBody QuizResult result) {
        QuizResult saved = quizService.saveQuizResult(result);
        return ResponseEntity.ok(saved);
    }

    @GetMapping("/history/{userId}")
    public ResponseEntity<List<QuizResult>> getHistory(@PathVariable Long userId) {
        List<QuizResult> history = quizService.getUserQuizHistory(userId);
        return ResponseEntity.ok(history);
    }
}
