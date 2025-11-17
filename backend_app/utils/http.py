from typing import Any, Dict, Optional

from flask import jsonify, request


def json_error(message: str, status: int, **extra: Any):
    payload = {"success": False, "error": message}
    payload.update(extra)
    return jsonify(payload), status


def parse_json_body() -> Optional[Dict[str, Any]]:
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return None
    return data
