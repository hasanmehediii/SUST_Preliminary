# QueueStorm Warmup - Ticket Classification System Plan

## Problem Analysis
The task requires building a production-ready, highly modular FastAPI backend that accepts customer support tickets, classifies them into predefined categories, determines the severity, assigns a department, and safely summarizes the ticket.

### Constraints & Requirements
1.  **No GPU Allowed**: The classification must rely on lightweight techniques such as regular expressions, keyword matching, and heuristics.
2.  **Multilingual Support**: Must handle English, Bengali (বাংলা), and Banglish (Bengali typed in English letters).
3.  **Strict Safety**: The generated `agent_summary` must strictly exclude any sensitive information such as OTPs, PINs, passwords, and card numbers.
4.  **Deployment Ready**: The solution must contain everything required to deploy on Render or Railway, avoiding hardcoded secrets.

## System Architecture
A modular FastAPI application will be used.
*   **`app/main.py`**: FastAPI app initialization and route definitions (`/health`, `/sort-ticket`).
*   **`app/models.py`**: Pydantic models for input validation (`TicketRequest`) and output structure (`TicketResponse`).
*   **`app/classifier.py`**: Keyword and RegEx-based rule engine for determining the `case_type`.
*   **`app/severity.py`**: Logic for deriving `severity` from the `case_type`.
*   **`app/department.py`**: Logic mapping the `case_type` to the appropriate `department`.
*   **`app/summarizer.py`**: Content filtering to strip PII/sensitive data and generate a safe, neutral summary.
*   **`app/utils.py`**: Helper functions for text normalization or confidence scoring.
*   **`tests/`**: Contains unit tests for API and core modules using `pytest`.

## Classification Strategy
Given the no-GPU constraint, a dictionary of intent-based regex patterns and keywords will be used. Text will be normalized (lowercased) prior to matching.
Explicit language localization is implemented:
*   **wrong_transfer**: wrong number, wrong person, wrong e send, ভুল নাম্বার, ভুল করে, vul number
*   **payment_failed**: balance deducted, failed, টাকা কেটে গেছে, taka kete geche, balance kete gese
*   **refund_request**: refund, ফেরত, taka ferot, রিফান্ড
*   **phishing_or_social_engineering**: otp, pin, password, scam, fraud, ওটিপি, প্রতারণা

## Severity Strategy
Severity mappings based on business rules:
*   `phishing_or_social_engineering` -> `critical`
*   `wrong_transfer` -> `high`
*   `payment_failed` -> `high`
*   `refund_request` -> `low`
*   `other` -> `low`

## Department Mapping
Department mappings based on business rules:
*   `wrong_transfer` -> `dispute_resolution`
*   `payment_failed` -> `payments_ops`
*   `refund_request` -> `customer_support`
*   `phishing_or_social_engineering` -> `fraud_risk`
*   `other` -> `customer_support`

## Human Review Logic
*   `human_review_required` = `True` IF `severity == 'critical'` OR `case_type == 'phishing_or_social_engineering'`.
*   Otherwise, `False`.

## Confidence Scoring
A robust heuristic based approach will be used:
*   **Strong exact match**: 0.90–0.98
*   **Multiple keyword matches**: 0.85–0.95
*   **Single keyword**: 0.70–0.80
*   **Fallback (other)**: 0.50

## Safe Summarization Strategy
The summarizer generates intent-based canned summaries instead of copying user text.
This guarantees:
* No OTP leakage
* No PIN leakage
* No passwords
* No card numbers
This is a very strong design decision that strictly enforces the safety rules.

## Logging Strategy
*   **INFO**: successful classifications
*   **WARNING**: low-confidence predictions
*   **ERROR**: exceptions

## Error Handling
*   **400**: Invalid request structure
*   **422**: Validation Error (e.g. Missing required fields in Pydantic model)
*   **500**: Unexpected server error

## API Design
1.  **`GET /health`**: Returns `{"status": "ok", "version": "1.0.0"}`.
2.  **`POST /sort-ticket`**: 
    *   **Input**: JSON matching `TicketRequest`.
    *   **Output**: JSON matching `TicketResponse`.

## Deployment Plan
*   **Containerization**: A `Dockerfile` is provided for containerizing the application.
*   **Render**: A `render.yaml` file configures an automatic deployment pipeline as a web service.
*   **Environment**: `.env.example` illustrates required variables.

## Future Improvements
*   Multilingual embeddings
*   Fine-tuned classifier
*   LLM-assisted safe summaries
*   Feedback-based retraining
*   Ticket priority ranking
