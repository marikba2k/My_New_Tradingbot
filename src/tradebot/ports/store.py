"""TradeStore Protocol."""
from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Protocol

from ..domain.models import Order, Fill, Signal


class TradeStore(ABC):
    """Abstract base class for trade storage."""
    
    @abstractmethod
    def save_signal(self, signal: Signal) -> None:
        """Save a trading signal."""
        pass
    
    @abstractmethod
    def save_order(self, order: Order) -> None:
        """Save an order."""
        pass
    
    @abstractmethod
    def save_fill(self, fill: Fill) -> None:
        """Save a fill."""
        pass
    
    @abstractmethod
    def get_signals(
        self,
        symbol: str | None = None,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
    ) -> list[Signal]:
        """Get signals with optional filters."""
        pass
    
    @abstractmethod
    def get_orders(
        self,
        symbol: str | None = None,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
    ) -> list[Order]:
        """Get orders with optional filters."""
        pass
    
    @abstractmethod
    def get_fills(
        self,
        symbol: str | None = None,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
    ) -> list[Fill]:
        """Get fills with optional filters."""
        pass

