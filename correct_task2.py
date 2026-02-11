import re
from typing import Iterable, Any

# Regular expression for validating email addresses
_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def count_valid_emails(emails: Iterable[Any]) -> int:
    if emails is None:
        return 0

    count = 0
    for email in emails:
        if not isinstance(email, str):
            continue

        email = email.strip()
        if _EMAIL_RE.fullmatch(email):
            count += 1

    return count
