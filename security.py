import re
from fastapi import HTTPException

DOMAIN_REGEX = re.compile(
    r"^(?:[a-zA-Z0-9-]+\\.)+[a-zA-Z]{2,}$"
)

def validate_domain(domain: str):
    if not DOMAIN_REGEX.match(domain):
        raise HTTPException(
            status_code=400,
            detail="Invalid domain format"
        )
    return domain.lower()
