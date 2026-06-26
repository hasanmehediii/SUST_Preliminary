# QueueStorm Warmup Solution Plan

## Objective

Build a REST API that classifies customer support tickets.

Endpoints:
- GET /health
- POST /sort-ticket

---

## Architecture

FastAPI backend with modular classification pipeline.

Pipeline:

Message
    ↓
Case Type Classifier
    ↓
Severity Detector
    ↓
Department Mapper
    ↓
Summary Generator
    ↓
Human Review Checker

---

## Case Types

1. wrong_transfer
2. payment_failed
3. refund_request
4. phishing_or_social_engineering
5. other

---

## Severity Logic

critical:
- OTP
- PIN
- password
- scam
- fraud

high:
- wrong transfer
- money lost
- deducted balance

medium:
- refund dispute

low:
- app issue
- general complaint

---

## Department Mapping

wrong_transfer → dispute_resolution

payment_failed → payments_ops

refund_request:
    low → customer_support
    disputed → dispute_resolution

phishing → fraud_risk

other → customer_support

---

## Human Review

True if:
- severity = critical
- case_type = phishing_or_social_engineering

---

## Confidence

Keyword count based:

Strong match:
0.9

Medium:
0.75

Weak:
0.6

Unknown:
0.4

---

## Deployment

Render or Railway.

Environment variables:
PORT
OPENAI_API_KEY (optional)

---

## Future Improvements

- Bengali support.
- Sentence transformers.
- Fine-tuned classifier.