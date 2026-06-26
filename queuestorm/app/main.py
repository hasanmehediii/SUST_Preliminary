from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
import logging

from app.models import TicketRequest, TicketResponse
from app.classifier import classify_ticket
from app.severity import determine_severity
from app.department import route_department
from app.summarizer import generate_safe_summary
from app.utils import requires_human_review

# Setup basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="QueueStorm Ticket Sorting API",
    description="API to classify and route customer support tickets safely.",
    version="1.0.0"
)

# Exception handler for 422 Unprocessable Entity (Missing fields, invalid structures)
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.error(f"422 Validation Error: {exc}")
    return JSONResponse(
        status_code=422,
        content={"detail": "Validation error: Missing or invalid request parameters."},
    )

@app.get("/health")
def health_check():
    """
    Health monitoring endpoint.
    """
    return {"status": "ok", "version": "1.0.0"}

@app.post("/sort-ticket", response_model=TicketResponse)
def sort_ticket(request: TicketRequest):
    """
    Classifies a ticket, assigns severity/department, flags for review, and generates a safe summary.
    """
    if not request.message:
        logger.error(f"400 Bad Request: Missing message in ticket {request.ticket_id}")
        raise HTTPException(status_code=400, detail="Invalid request: Missing ticket message.")
        
    try:
        case_type, confidence = classify_ticket(request.message)
        severity = determine_severity(case_type)
        department = route_department(case_type)
        agent_summary = generate_safe_summary(case_type)
        human_review = requires_human_review(case_type, severity)
        
        response = TicketResponse(
            ticket_id=request.ticket_id,
            case_type=case_type,
            severity=severity,
            department=department,
            agent_summary=agent_summary,
            human_review_required=human_review,
            confidence=confidence
        )
        
        if confidence < 0.70:
            logger.warning(f"Low confidence prediction for ticket {request.ticket_id}: {case_type} (Conf: {confidence})")
        else:
            logger.info(f"Successfully processed ticket {request.ticket_id}: {case_type} (Conf: {confidence})")
            
        return response
        
    except Exception as e:
        logger.error(f"500 Internal Server Error processing ticket {request.ticket_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Unexpected server error.")
