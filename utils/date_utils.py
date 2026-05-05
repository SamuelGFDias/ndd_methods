from datetime import datetime, timezone




def fromutcisoformat(date_str: str) -> datetime:
    """Converts a UTC ISO format string to a timezone-aware datetime object."""
    return datetime.fromisoformat(date_str).replace(tzinfo=timezone.utc)