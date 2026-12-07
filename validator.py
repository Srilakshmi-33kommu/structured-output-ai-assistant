"""Strict JSON parsing and validation for assistant responses."""
import json
from typing import Any
from prompts import CATEGORIES

class OutputValidationError(ValueError):
    """Raised when a model/simulator response violates the output contract."""

def validate_output(raw: str) -> dict:
    if not isinstance(raw, str) or not raw.strip():
        raise OutputValidationError("Empty response: expected a JSON object.")
    try:
        data: Any = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise OutputValidationError(f"Malformed JSON: {exc.msg}.") from exc

    if not isinstance(data, dict):
        raise OutputValidationError("Invalid structure: top-level JSON must be an object.")
    required = {"category", "response", "confidence"}
    missing = required - set(data)
    extra = set(data) - required
    if missing:
        raise OutputValidationError(f"Missing required field(s): {', '.join(sorted(missing))}.")
    if extra:
        raise OutputValidationError(f"Unexpected field(s): {', '.join(sorted(extra))}.")
    if data["category"] not in CATEGORIES:
        raise OutputValidationError(f"Invalid category: {data['category']!r}.")
    if not isinstance(data["response"], str) or not data["response"].strip():
        raise OutputValidationError("Response field must be a non-empty string.")
    confidence = data["confidence"]
    if isinstance(confidence, bool) or not isinstance(confidence, (int, float)) or not 0 <= confidence <= 1:
        raise OutputValidationError("Confidence must be a number between 0 and 1.")
    data["confidence"] = float(confidence)
    return data
