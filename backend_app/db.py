from typing import Any, Iterable, List

import pymysql

from backend_app.config import settings


def get_connection() -> pymysql.connections.Connection:
    """Return a MariaDB connection configured from env settings."""
    return pymysql.connect(
        host=settings.db_host,
        user=settings.db_user,
        password=settings.db_password,
        database=settings.db_name,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )


def execute_write(query: str, params: Iterable[Any]) -> int:
    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cursor:
                cursor.execute(query, tuple(params))
            conn.commit()
            return cursor.lastrowid
    finally:
        conn.close()


def execute_read(query: str, params: Iterable[Any]) -> List[dict]:
    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cursor:
                cursor.execute(query, tuple(params))
                return cursor.fetchall()
    finally:
        conn.close()
