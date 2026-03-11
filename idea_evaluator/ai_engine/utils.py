import json


def safe_json_parse(text: str, fallback_schema: dict):
    """
    Safely parse LLM JSON output.
    If parsing fails, return fallback schema.
    """

    try:
        return json.loads(text)
    except Exception:
        return fallback_schema
