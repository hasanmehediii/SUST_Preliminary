from .models import CaseType

# Instead of trying to clean the original user message which might inadvertently
# leak slightly modified PII, we provide standard, safe summaries based on intent.
# This guarantees 100% compliance with the safety rule (never asking/storing OTP, PIN, etc.).

SAFE_SUMMARIES = {
    CaseType.wrong_transfer: "Customer reports sending money to the wrong number/person.",
    CaseType.payment_failed: "Customer reports a failed transaction or unexpected balance deduction.",
    CaseType.refund_request: "Customer is requesting a refund.",
    CaseType.phishing_or_social_engineering: "Customer reports a potential phishing or social engineering attempt.",
    CaseType.other: "Customer reported an unspecified issue. Requires manual review."
}

def generate_safe_summary(case_type: CaseType) -> str:
    """
    Generates a safe agent summary that guarantees no PII (OTP, PIN, passwords, card numbers) is included.
    We use intent-based canned responses for maximum safety.
    """
    return SAFE_SUMMARIES.get(case_type, SAFE_SUMMARIES[CaseType.other])
