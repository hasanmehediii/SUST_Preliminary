# QueueStorm Warmup - Ticket Sorting API

This is a production-ready, modular FastAPI backend designed to classify customer support tickets without relying on GPU hardware.

## Features
- **FastAPI Backend**: Fast, modern Python web framework.
- **Multilingual Support**: Rules in English, Bengali, and Banglish.
- **Strict PII Safety**: Generates safe, neutral agent summaries.
- **Robust Validation**: Uses Pydantic to ensure input schemas.
- **Ready to Deploy**: Includes Dockerfile and render.yaml for Render/Railway deployment.

## Architecture
The application uses a modular structure to separate concerns:
*   `app.models`: Schema validation (Pydantic).
*   `app.classifier`: Intent extraction utilizing heuristics and regular expressions.
*   `app.severity` & `app.department`: Business logic mappings.
*   `app.summarizer`: Safe summarization stripped of PII.
*   `tests/`: Unit and integration testing using Pytest.

## Assumptions
*   Text inputs are relatively short and can be efficiently parsed via RegEx in real-time.
*   Providing a canned intent-based summary is the safest approach to guarantee no PII (OTP, PIN, passwords, card numbers) leaks.

## Local Setup Guide
1. **Clone and Enter Directory**:
   ```bash
   cd queuestorm
   ```
2. **Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Run Server**:
   ```bash
   uvicorn app.main:app --reload
   ```

## API Documentation (Swagger)
Once the server is running, navigate to:
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to view the automatic interactive API documentation.

## Running Tests
Run the pytest suite to verify correctness against the provided test cases:
```bash
pytest tests/
```

## Deployment Guide (Render)
1. Fork or push this repository to GitHub.
2. Sign up on [Render.com](https://render.com).
3. Click "New" -> "Blueprint".
4. Connect the repository. Render will automatically read `render.yaml` and provision the web service using the provided `Dockerfile`.

Alternatively, you can manually create a "Web Service" using Docker environment.

## Environment Variable Guide
See `.env.example`. When deploying, you can specify environment variables via your platform's dashboard.
*   `PORT`: Port to run the application on (Render injects this automatically).
