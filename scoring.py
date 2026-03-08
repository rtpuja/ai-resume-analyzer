"""
Score parsing and validation utilities.
Handles LLM response parsing with fallbacks.
"""

import json
import re


def parse_json_response(raw: str) -> dict:
    """
    Parse JSON from LLM response, handling common formatting issues.
    Strips markdown fences, trailing text, etc.
    """
    # Remove markdown code fences
    cleaned = re.sub(r"```json?\s*", "", raw)
    cleaned = re.sub(r"```\s*$", "", cleaned)
    cleaned = cleaned.strip()

    # Try direct parse
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass

    # Try extracting first JSON object
    match = re.search(r"\{[\s\S]*\}", cleaned)
    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            pass

    # Return fallback
    return {}


def clamp(value, lo=0, hi=100) -> int:
    """Clamp an integer between lo and hi."""
    try:
        return max(lo, min(hi, int(value)))
    except (TypeError, ValueError):
        return 50


def validate_analysis(data: dict) -> dict:
    """Validate and normalize ATS analysis response."""
    default_sections = {
        "Contact Info": 0,
        "Professional Summary": 0,
        "Work Experience": 0,
        "Skills": 0,
        "Education": 0,
        "Formatting": 0,
    }

    sections = {}
    raw_sections = data.get("sections", {})
    for key in default_sections:
        sections[key] = clamp(raw_sections.get(key, default_sections[key]))

    improvements = []
    for item in data.get("improvements", []):
        if isinstance(item, dict) and "title" in item:
            improvements.append({
                "title": str(item.get("title", "Suggestion")),
                "description": str(item.get("description", "")),
                "priority": item.get("priority", "medium")
                    if item.get("priority") in ("high", "medium", "low")
                    else "medium",
                "example": item.get("example"),
            })

    if not improvements:
        improvements = [{
            "title": "Analysis complete",
            "description": "No specific issues detected. Your resume looks solid!",
            "priority": "low",
            "example": None,
        }]

    return {
        "ats_score": clamp(data.get("ats_score", 50)),
        "quality_score": clamp(data.get("quality_score", 50)),
        "sections": sections,
        "improvements": improvements,
    }


def validate_job_match(data: dict) -> dict:
    """Validate and normalize job match response."""
    return {
        "score": clamp(data.get("score", 50)),
        "matching_skills": [
            str(s) for s in data.get("matching_skills", []) if s
        ],
        "missing_keywords": [
            str(k) for k in data.get("missing_keywords", []) if k
        ],
        "suggestions": [
            str(s) for s in data.get("suggestions", []) if s
        ],
    }
