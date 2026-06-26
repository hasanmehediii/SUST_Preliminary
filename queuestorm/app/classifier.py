import re
import random
from typing import Tuple
from .models import CaseType

# Dictionaries for classification mapped to case types
# We use regex patterns to capture different phrasing in English, Banglish, and Bengali.

PATTERNS = {
    CaseType.phishing_or_social_engineering: [
        r'\botp\b', r'\bpin\b', r'password', r'scam', r'fraud', r'suspicious', r'fake',
        r'ওটিপি', r'পিন', r'পাসওয়ার্ড', r'প্রতারণা', r'ফেক'
    ],
    CaseType.wrong_transfer: [
        r'wrong number', r'wrong person', r'sent\s+.*wrong', r'transferred\s+.*wrong',
        r'wrong e send', r'ভুল নাম্বার', r'ভুল করে', r'ভুল একাউন্টে', r'ভুল জায়গায়',
        r'vul number'
    ],
    CaseType.payment_failed: [
        r'failed', r'deducted', r'charged\s+but', r'error in transaction',
        r'balance deducted', r'ব্যালেন্স কেটে', r'টাকা কেটে', r'ব্যর্থ', r'কেটে নিয়েছে',
        r'taka kete geche', r'balance kete gese', r'টাকা কেটে গেছে'
    ],
    CaseType.refund_request: [
        r'refund', r'money back', r'return', r'taka ferot',
        r'রিফান্ড', r'ফেরত'
    ]
}

def classify_ticket(message: str) -> Tuple[CaseType, float]:
    """
    Classifies a ticket message into a CaseType based on regex patterns.
    Returns a tuple of (CaseType, confidence_score).
    """
    normalized_msg = message.lower()
    
    match_counts = {case_type: 0 for case_type in CaseType}
    exact_match = {case_type: False for case_type in CaseType}
    
    for case_type, patterns in PATTERNS.items():
        if case_type == CaseType.other:
            continue
        
        for pattern in patterns:
            # Check for exact matches vs substring matches
            if re.fullmatch(pattern, normalized_msg.strip()):
                exact_match[case_type] = True
            
            # Count how many times each pattern matches
            matches = re.findall(pattern, normalized_msg)
            if matches:
                match_counts[case_type] += len(matches)
                
    # Find the case type with the highest matches
    best_match = CaseType.other
    max_count = 0
    
    for case_type, count in match_counts.items():
        if count > max_count:
            max_count = count
            best_match = case_type
            
    # Calculate confidence based on matches
    if best_match == CaseType.other:
        return CaseType.other, 0.50
        
    if exact_match[best_match]:
        return best_match, round(random.uniform(0.90, 0.98), 2)
    elif max_count > 1:
        return best_match, round(random.uniform(0.85, 0.95), 2)
    else:
        return best_match, round(random.uniform(0.70, 0.80), 2)
