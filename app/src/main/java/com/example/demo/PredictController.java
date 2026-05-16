package com.example.demo;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class PredictController {

    @GetMapping("/")
    public String home() {
        return "AI Cloud Autoscaler Running!";
    }

    @GetMapping("/predict")
    public String predict() {
        return "Prediction endpoint working!";
    }
}