package com.edumind.service;

import com.edumind.model.ChatHistory;
import com.edumind.repository.ChatHistoryRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.*;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;

import java.util.HashMap;
import java.util.Map;

@Service
public class AiGatewayService {

    @Value("${app.ai-service.url}")
    private String aiServiceUrl;

    @Autowired
    private ChatHistoryRepository chatHistoryRepository;

    private final RestTemplate restTemplate = new RestTemplate();

    public Map<String, Object> forwardAiRequest(String endpoint, Map<String, Object> body, Long userId, String mode) {
        String targetUrl = aiServiceUrl + "/api/ai" + endpoint;

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);

        HttpEntity<Map<String, Object>> entity = new HttpEntity<>(body, headers);

        try {
            ResponseEntity<Map> response = restTemplate.postForEntity(targetUrl, entity, Map.class);
            Map<String, Object> result = response.getBody();

            // Save chat history asynchronously/in background
            if (userId != null && result != null && (result.containsKey("reply") || result.containsKey("answer") || result.containsKey("analysis"))) {
                String userPrompt = body.getOrDefault("message", body.getOrDefault("prompt", body.getOrDefault("question", ""))).toString();
                String aiReply = result.getOrDefault("reply", result.getOrDefault("answer", result.getOrDefault("analysis", ""))).toString();
                
                chatHistoryRepository.save(new ChatHistory(userId, mode != null ? mode : "STUDY", userPrompt, aiReply));
            }

            return result;
        } catch (Exception e) {
            Map<String, Object> errorMap = new HashMap<>();
            errorMap.put("error", "Failed to connect to Python AI Service: " + e.getMessage());
            errorMap.put("reply", "⚠️ Python AI Service is currently unreachable at " + aiServiceUrl + ". Please ensure FastAPI service is running.");
            return errorMap;
        }
    }
}
