from typing import Any, Dict, Iterable, List

from backend_app.db import execute_read, execute_write
from backend_app.diagnostic.constants import INSERT_SQL, SELECT_SQL


def create_request(payload: Dict[str, Any]) -> int:
    params: Iterable[Any] = (
        payload["full_name"],
        payload["company"],
        payload["role_title"],
        payload["email"],
        payload["phone"],
        payload["context_summary"],
        payload["main_pain"],
        payload["motivation"],
    )
    return execute_write(INSERT_SQL, params)


def list_requests(limit: int) -> List[Dict[str, Any]]:
    return execute_read(SELECT_SQL, (limit,))
