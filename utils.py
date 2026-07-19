"""
CareerPath Agent — Utility functions
Robust JSON parsing for Gemini API responses.
"""

import json
import re


def robust_json_parse(text: str) -> dict:
    """
    Robustly parse JSON from Gemini responses that may contain
    extra text, markdown fences, or multiple JSON objects.
    """
    if not text or not text.strip():
        return {"error": "Empty response from model"}

    # Step 1: Try direct parse
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Step 2: Strip markdown code fences
    cleaned = re.sub(r"```(?:json)?\s*", "", text)
    cleaned = cleaned.strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass

    # Step 3: Find the FIRST complete top-level JSON object using brace counting
    brace_count = 0
    start_idx = None
    for i, ch in enumerate(cleaned):
        if ch == '{':
            if brace_count == 0:
                start_idx = i
            brace_count += 1
        elif ch == '}':
            brace_count -= 1
            if brace_count == 0 and start_idx is not None:
                candidate = cleaned[start_idx:i + 1]
                try:
                    return json.loads(candidate)
                except json.JSONDecodeError:
                    start_idx = None
                    continue

    # Step 4: Brute force — find outermost { and }
    first_brace = cleaned.find("{")
    last_brace = cleaned.rfind("}")
    if first_brace != -1 and last_brace > first_brace:
        candidate = cleaned[first_brace:last_brace + 1]
        try:
            return json.loads(candidate)
        except json.JSONDecodeError:
            pass

    return {"error": "Failed to parse JSON from model response", "raw": text[:500]}
