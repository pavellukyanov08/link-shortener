import string
import random

from app.db import get_connection


ALPHABET = string.ascii_letters + string.digits


def generate_code(length: int) -> str:
    return "".join(random.choices(ALPHABET, k=length))


def generate_unique_code(length: int = 6, max_attempts: int = 10) -> str:
    for _ in range(max_attempts):
        code = generate_code(length)
        with get_connection() as conn:
            cur = conn.execute("SELECT 1 FROM links WHERE code = ?", (code,))
            if not cur.fetchone():
                return code
    raise Exception("Unable to generate unique code")
