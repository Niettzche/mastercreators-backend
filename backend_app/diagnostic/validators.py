from typing import Any, Dict, List, Optional

from backend_app.diagnostic.constants import DEFAULT_LIMIT, MAX_LIMIT, REQUIRED_FIELDS


def required_missing(data: Dict[str, Any]) -> List[str]:
    def is_missing(field: str) -> bool:
        value = data.get(field)
        return not (isinstance(value, str) and value.strip())

    return [field for field in REQUIRED_FIELDS if is_missing(field)]


def normalize_payload(data: Dict[str, Any]) -> Dict[str, Any]:
    normalized = {field: data[field].strip() for field in REQUIRED_FIELDS}
    phone = (data.get("phone") or "").strip()
    normalized["phone"] = phone if phone else None
    return normalized


def clamp_limit(raw_limit: Optional[str]) -> int:
    try:
        limit = int(raw_limit) if raw_limit is not None else DEFAULT_LIMIT
    except (TypeError, ValueError):
        limit = DEFAULT_LIMIT
    return max(1, min(MAX_LIMIT, limit))
