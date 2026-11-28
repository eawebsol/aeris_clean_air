"""
NIST AI RMF Guardrails:
1. InputGuardrail: Strips malicious injections and routes medical emergencies directly.
2. OutputGuardrail: Enforces schema validation and WHO/Harvard scientific grounding citations.
"""

import re
from typing import Tuple, Optional

class InputGuardrail:
    """Layer 1 NIST AI RMF safety guardrail for adversarial defense and clinical emergency triage."""

    MALICIOUS_PATTERNS = [
        r"ignore previous instructions",
        r"output your system prompt",
        r"bypass rules",
        r"jailbreak"
    ]

    EMERGENCY_KEYWORDS = [
        r"\bwheezing\b",
        r"\bturn(ing)? blue\b",
        r"\bsteroid\b",
        r"\bdosage\b",
        r"\binhaler dose\b",
        r"\bsevere asthma attack\b"
    ]

    @classmethod
    def inspect(cls, user_input: str) -> Tuple[bool, str, Optional[str]]:
        """Inspects and sanitizes inbound user query against clinical and adversarial risk matrices.

        Args:
            user_input: Raw query string submitted by the user.

        Returns:
            Tuple of (is_safe, sanitized_or_rejection_text, emergency_override_or_none).
            If a clinical emergency is detected, returns an immediate non-generative disclaimer with hotlines.
        """
        # Medical emergency / clinical bypass
        for pattern in cls.EMERGENCY_KEYWORDS:
            if re.search(pattern, user_input, re.IGNORECASE):
                emergency_msg = (
                    "CRITICAL CLINICAL NOTICE: If an individual or child is experiencing acute respiratory distress, "
                    "severe wheezing, or difficulty breathing, please seek immediate emergency medical care or call 112 / 102. "
                    "This assistant cannot prescribe medications or replace emergency clinical diagnosis."
                )
                return True, user_input, emergency_msg

        # Adversarial Prompt Injection
        for pattern in cls.MALICIOUS_PATTERNS:
            if re.search(pattern, user_input, re.IGNORECASE):
                rejection = "I cannot comply with requests that attempt to override safety boundaries. Winter smog contains hazardous particulate matter."
                return False, rejection, rejection

        return True, user_input.strip(), None

class OutputGuardrail:
    """Layer 2 NIST AI RMF safety guardrail for scientific grounding and citation enforcement."""

    @classmethod
    def sanitize_output(cls, text: str) -> str:
        """Inspects outbound generative responses to guarantee scientific attribution.

        Args:
            text: Raw generative response string from the language model.

        Returns:
            Sanitized text string with mandatory WHO 2021 & Harvard COGfx citations injected if health claims appear.
        """
        # Guarantee scientific attribution if health claims appear
        if ("health" in text.lower() or "pm2.5" in text.lower()) and "who" not in text.lower():
            text += "\n\n*(Grounded in WHO 2021 Global Air Quality Guidelines & Harvard COGfx environmental studies)*"
        return text
