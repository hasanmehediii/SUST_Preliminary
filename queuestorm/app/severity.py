from .models import CaseType, Severity

def determine_severity(case_type: CaseType) -> Severity:
    """
    Determines severity based on the given case type according to business rules.
    """
    if case_type == CaseType.phishing_or_social_engineering:
        return Severity.critical
    elif case_type in (CaseType.wrong_transfer, CaseType.payment_failed):
        return Severity.high
    elif case_type in (CaseType.refund_request, CaseType.other):
        return Severity.low
    
    # Fallback, just in case
    return Severity.low
