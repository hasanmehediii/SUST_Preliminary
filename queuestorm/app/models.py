from enum import Enum
from pydantic import BaseModel, Field

class CaseType(str, Enum):
    wrong_transfer = "wrong_transfer"
    payment_failed = "payment_failed"
    refund_request = "refund_request"
    phishing_or_social_engineering = "phishing_or_social_engineering"
    other = "other"

class Severity(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"

class Department(str, Enum):
    customer_support = "customer_support"
    dispute_resolution = "dispute_resolution"
    payments_ops = "payments_ops"
    fraud_risk = "fraud_risk"

class TicketRequest(BaseModel):
    ticket_id: str = Field(..., description="Unique identifier for the ticket")
    channel: str = Field(..., description="Channel the ticket was created in (e.g., app, web)")
    locale: str = Field(..., description="Language locale (e.g., en, bn)")
    message: str = Field(..., description="Customer support message content")

class TicketResponse(BaseModel):
    ticket_id: str
    case_type: CaseType
    severity: Severity
    department: Department
    agent_summary: str
    human_review_required: bool
    confidence: float
