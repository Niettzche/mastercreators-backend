from typing import Tuple

REQUIRED_FIELDS: Tuple[str, ...] = (
    "full_name",
    "company",
    "role_title",
    "email",
    "context_summary",
    "main_pain",
    "motivation",
)

DEFAULT_LIMIT = 10
MAX_LIMIT = 100

INSERT_SQL = """
    INSERT INTO diagnostic_requests
    (full_name, company, role_title, email, phone,
     context_summary, main_pain, motivation)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""

SELECT_SQL = """
    SELECT id, full_name, company, role_title, email,
           phone, context_summary, main_pain, motivation,
           created_at
    FROM diagnostic_requests
    ORDER BY created_at DESC
    LIMIT %s
"""
