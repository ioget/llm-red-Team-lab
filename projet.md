Week 1: LLM Red Teaming & Prompt Injection
Ollama + Garak + Python + BurpSuite
Objective: Assess the security posture of a locally deployed Large Language Model by
executing structured red team exercises targeting prompt injection, jailbreaks, and data
extraction vulnerabilities and then implement and validate mitigations.
Activities
• Install and configure Ollama with an open-source model (Llama 3 or Mistral).
• Set up a simple REST API wrapper around the model using FastAPI.
• Execute manual prompt injection attacks (direct, indirect, role-override).
• Perform jailbreak attempts using known 2025–2026 techniques (DAN variants,
context stuffing, multi-turn manipulation).
• Run automated vulnerability scanning using Garak against the deployed model.
• Attempt system prompt extraction and sensitive data leakage scenarios.
• Intercept and manipulate API requests using BurpSuite.
• Implement input/output guardrails and retest to measure mitigation effectiveness.
• Document all attack vectors, payloads, and results.
Expected Outcome
• Functional local LLM deployment with API interface.
• Documented attack surface with categorized vulnerabilities.
• Implemented guardrails with before/after comparison.
What to Submit
• Ollama + FastAPI Deployment Report
• Garak Scan Results
• Manual Attack Payload Log with outcomes
• BurpSuite intercept screenshots
• Mitigation Implementation Report
• Security Validation Summary

