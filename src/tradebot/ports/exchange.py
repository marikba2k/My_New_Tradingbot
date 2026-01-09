"""ExchangeClient Protocol / ABC."""
from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import datetime
from decimal import Decimal
from typing import Protocol

from ..domain.models import Balance, Order, OrderIntent


class CandleData(Protocol):
    """Protocol for candle data."""
    timestamp: datetime
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    volume: Decimal


class ExchangeClient(ABC):
    """Abstract base class for exchange clients."""
    
    @abstractmethod
    def get_balance(self) -> Balance:
        """Get account balance."""
        pass
    
    @abstractmethod
    def get_candles(
        self,
        symbol: str,
        interval: str,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
        limit: int = 200,
    ) -> list[CandleData]:
        """Fetch historical candles.
        
        Args:
            symbol: Trading symbol
            interval: Candle interval (e.g., "1m", "5m", "1h", "1d")
            start_time: Optional start time
            end_time: Optional end time
            limit: Maximum number of candles to return
            
        Returns:
            List of candle data
        """
        pass
    
    @abstractmethod
    def place_order(self, intent: OrderIntent) -> Order:
        """Place an order.
        
        Args:
            intent: Order intent
            
        Returns:
            Placed order
        """
        pass
    
    @abstractmethod
    def cancel_order(self, order_id: str, symbol: str) -> bool:
        """Cancel an order.
        
        Args:
            order_id: Order ID to cancel
            symbol: Trading symbol
            
        Returns:
            True if cancellation was successful
        """
        pass
    
    @abstractmethod
    def get_order_status(self, order_id: str, symbol: str) -> Order:
        """Get order status.
        
        Args:
            order_id: Order ID
            symbol: Trading symbol
            
        Returns:
            Order with current status
        """
        pass

