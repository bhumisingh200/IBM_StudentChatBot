package com.edumind.controller;

import com.edumind.service.AiGatewayService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/ai-proxy")
public class AiProxyController {

    @Autowired
    private AiGatewayService aiGatewayService;

    @PostMapping("/classify")
    public ResponseEntity<?> classify(@RequestBody Map<String, Object> body) {
        return ResponseEntity.ok(aiGatewayService.forwardAiRequest("/classify", body, null, "CLASSIFY"));
    }

    @PostMapping("/chat")
    public ResponseEntity<?> chat(@RequestBody Map<String, Object> body, @RequestParam(required = false) Long userId) {
        return ResponseEntity.ok(aiGatewayService.forwardAiRequest("/chat", body, userId, "STUDY"));
    }

    @PostMapping("/coding")
    public ResponseEntity<?> coding(@RequestBody Map<String, Object> body, @RequestParam(required = false) Long userId) {
        return ResponseEntity.ok(aiGatewayService.forwardAiRequest("/coding", body, userId, "CODING"));
    }

    @PostMapping("/quiz/generate")
    public ResponseEntity<?> generateQuiz(@RequestBody Map<String, Object> body) {
        return ResponseEntity.ok(aiGatewayService.forwardAiRequest("/quiz/generate", body, null, "QUIZ"));
    }

    @PostMapping("/quiz/evaluate")
    public ResponseEntity<?> evaluateQuiz(@RequestBody Map<String, Object> body) {
        return ResponseEntity.ok(aiGatewayService.forwardAiRequest("/quiz/evaluate", body, null, "QUIZ"));
    }

    @PostMapping("/college/ask")
    public ResponseEntity<?> collegeAsk(@RequestBody Map<String, Object> body, @RequestParam(required = false) Long userId) {
        return ResponseEntity.ok(aiGatewayService.forwardAiRequest("/college/ask", body, userId, "COLLEGE"));
    }

    @PostMapping("/complaint/classify")
    public ResponseEntity<?> complaintClassify(@RequestBody Map<String, Object> body) {
        return ResponseEntity.ok(aiGatewayService.forwardAiRequest("/complaint/classify", body, null, "COMPLAINT"));
    }
}
