"""Domain models: Money, Balance, Signal, OrderIntent, etc."""
from __future__ import annotations
from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime


@dataclass(frozen=True)
class Money:
    """Represents a monetary amount with currency."""
    amount: Decimal
    currency: str
    
    def __post_init__(self):
        if self.amount < 0:
            raise ValueError("Amount cannot be negative")


@dataclass(frozen=True)
class Balance:
    """Account balance information."""
    available: Money
    locked: Money
    total: Money


@dataclass(frozen=True)
class Signal:
    """Trading signal from strategy."""
    symbol: str
    side: str  # "BUY" or "SELL"
    timestamp: datetime
    confidence: float  # 0.0 to 1.0


@dataclass(frozen=True)
class OrderIntent:
    """Intent to place an order (before execution)."""
    symbol: str
    side: str  # "BUY" or "SELL"
    quantity: Decimal
    order_type: str  # "MARKET", "LIMIT", etc.
    price: Decimal | None = None  # Required for LIMIT orders


@dataclass(frozen=True)
class Order:
    """Placed order information."""
    order_id: str
    symbol: str
    side: str
    quantity: Decimal
    order_type: str
    price: Decimal | None
    status: str  # "NEW", "FILLED", "CANCELLED", etc.
    timestamp: datetime


@dataclass(frozen=True)
class Fill:
    """Order fill information."""
    fill_id: str
    order_id: str
    symbol: str
    side: str
    quantity: Decimal
    price: Decimal
    timestamp: datetime

