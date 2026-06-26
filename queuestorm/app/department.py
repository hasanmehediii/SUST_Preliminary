from .models import CaseType, Department

def route_department(case_type: CaseType) -> Department:
    """
    Routes the ticket to the correct department based on the case type.
    """
    if case_type == CaseType.wrong_transfer:
        return Department.dispute_resolution
    elif case_type == CaseType.payment_failed:
        return Department.payments_ops
    elif case_type == CaseType.refund_request:
        return Department.customer_support
    elif case_type == CaseType.phishing_or_social_engineering:
        return Department.fraud_risk
    elif case_type == CaseType.other:
        return Department.customer_support
    
    # Fallback
    return Department.customer_support
