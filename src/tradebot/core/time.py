"""UTC helpers and injectable Clock for time operations."""
from __future__ import annotations
from datetime import datetime, timezone
from typing import Protocol


class Clock(Protocol):
    """Protocol for time operations (allows dependency injection for testing)."""
    
    def now(self) -> datetime:
        """Get current UTC datetime."""
        ...


class SystemClock:
    """System clock implementation using real time."""
    
    def now(self) -> datetime:
        """Get current UTC datetime."""
        return datetime.now(timezone.utc)


def utc_now() -> datetime:
    """Get current UTC datetime (convenience function)."""
    return datetime.now(timezone.utc)


def utc_timestamp() -> float:
    """Get current UTC timestamp (seconds since epoch)."""
    return datetime.now(timezone.utc).timestamp()

