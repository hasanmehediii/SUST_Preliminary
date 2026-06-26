from .models import CaseType, Severity

def requires_human_review(case_type: CaseType, severity: Severity) -> bool:
    """
    Determines if a ticket requires human review based on business rules.
    - severity == critical
      OR
    - case_type == phishing_or_social_engineering
    """
    if severity == Severity.critical or case_type == CaseType.phishing_or_social_engineering:
        return True
    return False
